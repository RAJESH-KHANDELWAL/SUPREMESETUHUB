"""Secure, provider-agnostic contact verification and one-time receipts.

Delivery is delegated to an injected adapter. OTPs and receipts are never
returned by this service or stored in plaintext.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import time
from typing import Callable, Mapping, Optional

from backend.database.service import DatabaseService


class ContactVerificationService:
    """Issue and verify short-lived OTP challenges for a user's contact."""

    OTP_TTL_SECONDS = 300
    RECEIPT_TTL_SECONDS = 600
    MAX_ATTEMPTS = 5
    MAX_CHALLENGES_PER_WINDOW = 5
    RATE_WINDOW_SECONDS = 900
    OTP_DIGITS = 6
    ALLOWED_CHANNELS = {"EMAIL", "SMS", "WHATSAPP", "TELEGRAM"}
    ALLOWED_PURPOSES = {"CONTACT_VERIFY", "IDENTITY_CHANGE", "RECOVERY"}

    def __init__(
        self,
        database_service: Optional[DatabaseService] = None,
        delivery_adapter: Optional[Callable[[str, str, str], None]] = None,
        pepper: Optional[str] = None,
    ) -> None:
        self.database = database_service or DatabaseService()
        self.delivery_adapter = delivery_adapter
        self._pepper = pepper or os.getenv("SUPREME_CONTACT_VERIFICATION_PEPPER", "")
        if not self._pepper or len(self._pepper) < 32:
            raise RuntimeError(
                "SUPREME_CONTACT_VERIFICATION_PEPPER must be configured with at least 32 characters."
            )
        self.initialize()

    def initialize(self) -> None:
        """Create verification tables in the existing central database."""
        self.database.initialize()
        self.database.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_verification_challenges (
                challenge_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                channel TEXT NOT NULL,
                target_hash TEXT NOT NULL,
                purpose TEXT NOT NULL,
                changes_hash TEXT NOT NULL,
                otp_hash TEXT NOT NULL,
                created_at INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                attempts INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'PENDING'
            )
            """
        )
        self.database.execute(
            """
            CREATE INDEX IF NOT EXISTS ix_contact_challenge_user_created
            ON contact_verification_challenges(user_id, created_at)
            """
        )
        self.database.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_verification_receipts (
                receipt_id TEXT PRIMARY KEY,
                receipt_hash TEXT NOT NULL UNIQUE,
                user_id TEXT NOT NULL,
                purpose TEXT NOT NULL,
                changes_hash TEXT NOT NULL,
                created_at INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                used_at INTEGER
            )
            """
        )

    @staticmethod
    def _canonical_changes(changes: Optional[Mapping[str, str]]) -> dict:
        if not changes:
            return {}
        normalized = {}
        for key, value in changes.items():
            if key not in {"username", "email"} or not isinstance(value, str):
                raise ValueError("Only username and email identity changes are supported.")
            normalized[key] = value.strip().lower() if key == "email" else value.strip()
            if not normalized[key]:
                raise ValueError("Identity change values cannot be empty.")
        if not normalized:
            raise ValueError("Identity change details are required.")
        return normalized

    @staticmethod
    def _json_hash(value: Mapping[str, str]) -> str:
        encoded = json.dumps(dict(value), sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def _digest(self, purpose: str, value: str) -> str:
        message = f"{purpose}:{value}".encode("utf-8")
        return hmac.new(self._pepper.encode("utf-8"), message, hashlib.sha256).hexdigest()

    def issue_challenge(
        self,
        user_id: str,
        *,
        channel: str,
        target: str,
        purpose: str = "CONTACT_VERIFY",
        identity_changes: Optional[Mapping[str, str]] = None,
    ) -> dict:
        """Create a challenge and deliver its OTP using the configured adapter.

        The raw OTP is passed only to the trusted delivery adapter and is never
        included in the returned value or persisted.
        """
        if self.delivery_adapter is None:
            raise RuntimeError("No contact delivery provider is configured.")
        user_id = user_id.strip()
        channel = channel.strip().upper()
        purpose = purpose.strip().upper()
        target = target.strip()
        if not user_id or not target:
            raise ValueError("User ID and contact target are required.")
        if channel not in self.ALLOWED_CHANNELS:
            raise ValueError("Unsupported verification channel.")
        if purpose not in self.ALLOWED_PURPOSES:
            raise ValueError("Unsupported verification purpose.")
        if self.database.fetchone("SELECT user_id FROM users WHERE user_id = ?", (user_id,)) is None:
            raise ValueError("User does not exist.")

        changes = self._canonical_changes(identity_changes) if purpose == "IDENTITY_CHANGE" else {}
        if purpose != "IDENTITY_CHANGE" and identity_changes:
            raise ValueError("Identity changes can only be bound to IDENTITY_CHANGE challenges.")
        if "email" in changes and (
            channel != "EMAIL" or target.casefold() != changes["email"].casefold()
        ):
            raise ValueError("A new email address must be verified through that exact email address.")

        now = int(time.time())
        recent = self.database.fetchone(
            """
            SELECT COUNT(*) AS total
            FROM contact_verification_challenges
            WHERE user_id = ? AND created_at >= ?
            """,
            (user_id, now - self.RATE_WINDOW_SECONDS),
        )
        if int(recent["total"]) >= self.MAX_CHALLENGES_PER_WINDOW:
            raise PermissionError("Verification rate limit reached. Try again later.")

        otp = f"{secrets.randbelow(10 ** self.OTP_DIGITS):0{self.OTP_DIGITS}d}"
        challenge_id = "CV-" + secrets.token_hex(16).upper()
        otp_hash = self._digest("otp", f"{challenge_id}:{otp}")
        target_hash = self._digest("target", f"{channel}:{target.casefold()}")
        changes_hash = self._json_hash(changes)

        self.database.execute(
            """
            INSERT INTO contact_verification_challenges (
                challenge_id, user_id, channel, target_hash, purpose,
                changes_hash, otp_hash, created_at, expires_at, attempts, status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, 'PENDING')
            """,
            (
                challenge_id, user_id, channel, target_hash, purpose,
                changes_hash, otp_hash, now, now + self.OTP_TTL_SECONDS,
            ),
        )
        try:
            self.delivery_adapter(channel, target, otp)
        except Exception:
            self.database.execute(
                "UPDATE contact_verification_challenges SET status = 'DELIVERY_FAILED' WHERE challenge_id = ?",
                (challenge_id,),
            )
            raise

        return {
            "challenge_id": challenge_id,
            "channel": channel,
            "expires_in_seconds": self.OTP_TTL_SECONDS,
            "max_attempts": self.MAX_ATTEMPTS,
            "status": "SENT",
        }

    def verify_otp(self, user_id: str, challenge_id: str, otp: str) -> dict:
        """Verify an OTP and return a one-time receipt, never the OTP."""
        user_id = user_id.strip()
        challenge_id = challenge_id.strip()
        if not otp or not otp.isdigit() or len(otp) != self.OTP_DIGITS:
            raise ValueError("Enter the six-digit verification code.")

        # Serialize attempts and successful verification so parallel requests
        # cannot exceed the attempt limit or mint multiple receipts.
        self.database.begin()
        try:
            row = self.database.fetchone(
                "SELECT * FROM contact_verification_challenges WHERE challenge_id = ? AND user_id = ?",
                (challenge_id, user_id),
            )
            now = int(time.time())
            if row is None or row["status"] != "PENDING":
                raise PermissionError("Verification challenge is invalid or unavailable.")
            if int(row["expires_at"]) <= now:
                self.database.execute(
                    "UPDATE contact_verification_challenges SET status = 'EXPIRED' WHERE challenge_id = ? AND status = 'PENDING'",
                    (challenge_id,),
                )
                self.database.commit()
                raise PermissionError("Verification code has expired.")
            if int(row["attempts"]) >= self.MAX_ATTEMPTS:
                self.database.execute(
                    "UPDATE contact_verification_challenges SET status = 'LOCKED' WHERE challenge_id = ? AND status = 'PENDING'",
                    (challenge_id,),
                )
                self.database.commit()
                raise PermissionError("Maximum verification attempts reached.")

            supplied_hash = self._digest("otp", f"{challenge_id}:{otp}")
            if not hmac.compare_digest(supplied_hash, row["otp_hash"]):
                attempts = int(row["attempts"]) + 1
                status = "LOCKED" if attempts >= self.MAX_ATTEMPTS else "PENDING"
                self.database.execute(
                    "UPDATE contact_verification_challenges SET attempts = ?, status = ? WHERE challenge_id = ? AND status = 'PENDING'",
                    (attempts, status, challenge_id),
                )
                self.database.commit()
                raise PermissionError("Verification code is incorrect.")

            receipt = secrets.token_urlsafe(32)
            receipt_id = "CVR-" + secrets.token_hex(12).upper()
            receipt_hash = self._digest("receipt", receipt)
            self.database.execute(
                """
                INSERT INTO contact_verification_receipts (
                    receipt_id, receipt_hash, user_id, purpose, changes_hash,
                    created_at, expires_at, used_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, NULL)
                """,
                (
                    receipt_id, receipt_hash, user_id, row["purpose"],
                    row["changes_hash"], now, now + self.RECEIPT_TTL_SECONDS,
                ),
            )
            cursor = self.database.execute(
                "UPDATE contact_verification_challenges SET status = 'VERIFIED' WHERE challenge_id = ? AND status = 'PENDING'",
                (challenge_id,),
            )
            if cursor.rowcount != 1:
                raise PermissionError("Verification challenge has already been consumed.")
            self.database.commit()
            return {
                "verified": True,
                "receipt": receipt,
                "receipt_expires_in_seconds": self.RECEIPT_TTL_SECONDS,
                "purpose": row["purpose"],
            }
        except Exception:
            if self.database._transaction_active:
                self.database.rollback()
            raise

    def verify_identity_change_receipt(
        self,
        user_id: str,
        identifier_changes: Mapping[str, str],
        verification_receipt: str,
    ) -> bool:
        """Validate and atomically consume a receipt for exact identity changes."""
        if not verification_receipt:
            return False
        try:
            changes = self._canonical_changes(identifier_changes)
        except (TypeError, ValueError):
            return False
        now = int(time.time())
        receipt_hash = self._digest("receipt", verification_receipt)
        changes_hash = self._json_hash(changes)
        row = self.database.fetchone(
            """
            SELECT receipt_id, changes_hash, expires_at
            FROM contact_verification_receipts
            WHERE receipt_hash = ? AND user_id = ? AND purpose = 'IDENTITY_CHANGE'
              AND used_at IS NULL
            """,
            (receipt_hash, user_id),
        )
        if row is None or int(row["expires_at"]) <= now:
            return False
        if not hmac.compare_digest(row["changes_hash"], changes_hash):
            return False
        cursor = self.database.execute(
            """
            UPDATE contact_verification_receipts
            SET used_at = ?
            WHERE receipt_id = ? AND user_id = ? AND used_at IS NULL AND expires_at > ?
            """,
            (now, row["receipt_id"], user_id, now),
        )
        return cursor.rowcount == 1


__all__ = ["ContactVerificationService"]
