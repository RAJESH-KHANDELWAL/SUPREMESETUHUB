
"""User persistence and authentication services."""

from __future__ import annotations

import hashlib
import hmac
import re
import secrets
from typing import Optional

from backend.database.service import DatabaseService
from backend.identity.generator import IdentityGenerator
from backend.authentication.user_management.model import User


class UserService:
    """Manage users and securely store password hashes."""

    PASSWORD_ITERATIONS = 310000
    PASSWORD_SALT_BYTES = 32

    def __init__(self, identifier_verifier=None, database_service=None):
        self.database = database_service or DatabaseService()
        # Fail closed: identifier changes are disabled until the contact-
        # verification ecosystem injects a verifier that validates a
        # one-time, user-bound verification receipt.
        self.identifier_verifier = identifier_verifier
        self.initialize()

    def initialize(self):
        """Create and migrate the users table."""
        self.database.initialize()

        self.database.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL,
                phone TEXT NOT NULL DEFAULT '',
                password TEXT,
                password_hash TEXT,
                role TEXT NOT NULL DEFAULT 'USER',
                status TEXT NOT NULL DEFAULT 'ACTIVE',
                phone_no TEXT NOT NULL DEFAULT '',
                mobile_no TEXT NOT NULL DEFAULT '',
                whatsapp_no TEXT NOT NULL DEFAULT ''
            )
            """
        )

        # Add new profile fields to existing databases.
        columns = {
            row["name"]
            for row in self.database.fetchall("PRAGMA table_info(users)")
        }

        for column in ("phone_no", "mobile_no", "whatsapp_no"):
            if column not in columns:
                self.database.execute(
                    f"ALTER TABLE users ADD COLUMN {column} TEXT NOT NULL DEFAULT ''"
                )

        # Enforce case-insensitive email uniqueness for all existing and new users.
        duplicate_email = self.database.fetchone(
            """SELECT LOWER(email) AS normalized_email
               FROM users GROUP BY LOWER(email) HAVING COUNT(*) > 1 LIMIT 1"""
        )
        if duplicate_email:
            raise RuntimeError(
                "Duplicate email addresses exist; resolve them before enabling the unique email constraint."
            )
        self.database.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS ux_users_email_lower ON users(LOWER(email))"
        )

        self._migrate_legacy_passwords()

    def _migrate_legacy_passwords(self):
        """Convert legacy plaintext passwords to PBKDF2 hashes."""
        rows = self.database.fetchall(
            """
            SELECT user_id, password
            FROM users
            WHERE password IS NOT NULL
              AND password != ''
              AND (password_hash IS NULL OR password_hash = '')
            """
        )

        for row in rows:
            password_hash = self._hash_password(row["password"])
            self.database.execute(
                """
                UPDATE users
                SET password_hash = ?, password = NULL
                WHERE user_id = ?
                """,
                (password_hash, row["user_id"]),
            )

    @classmethod
    def _hash_password(cls, password: str) -> str:
        """Create a PBKDF2-HMAC-SHA256 password hash."""
        if not password:
            raise ValueError("Password is required.")

        salt = secrets.token_bytes(cls.PASSWORD_SALT_BYTES)
        derived_key = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            cls.PASSWORD_ITERATIONS,
        )

        return (
            f"pbkdf2_sha256${cls.PASSWORD_ITERATIONS}$"
            f"{salt.hex()}${derived_key.hex()}"
        )

    @classmethod
    def _verify_password_hash(
        cls,
        password: str,
        stored_hash: str,
    ) -> bool:
        """Verify a PBKDF2 password hash."""
        try:
            algorithm, iterations, salt_hex, hash_hex = stored_hash.split("$")

            if algorithm != "pbkdf2_sha256":
                return False

            salt = bytes.fromhex(salt_hex)
            expected_hash = bytes.fromhex(hash_hex)

            actual_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt,
                int(iterations),
            )

            return hmac.compare_digest(actual_hash, expected_hash)

        except (ValueError, TypeError):
            return False

    @staticmethod
    def _generate_user_id() -> str:
        """Use the canonical permanent 16-character hexadecimal User ID generator."""
        return IdentityGenerator.generate_user_id()

    @staticmethod
    def _generate_username() -> str:
        """Generate a username for a new account."""
        return f"USR_{secrets.token_hex(6).upper()}"

    def create_user(
        self,
        full_name: str,
        username: str = "",
        email: str = "",
        phone: str = "",
        password: str = "",
        role: str = "USER",
        status: str = "ACTIVE",
        user_id: Optional[str] = None,
        phone_no: str = "",
        mobile_no: str = "",
        whatsapp_no: str = "",
    ) -> User:
        """Create a user with optional profile contact details."""
        full_name = full_name.strip()
        username = username.strip()
        email = email.strip().lower()
        phone = phone.strip()
        phone_no = phone_no.strip()
        mobile_no = mobile_no.strip()
        whatsapp_no = whatsapp_no.strip()
        role = role.strip().upper()
        status = status.strip().upper()

        if not full_name:
            raise ValueError("Full name is required.")

        if not email:
            raise ValueError("Email is required.")

        if not password:
            raise ValueError("Password is required.")

        if not username:
            username = self._generate_username()

        if self.search_user_by_username(username):
            raise ValueError("Username already exists.")

        existing_email = self.database.fetchone(
            "SELECT user_id FROM users WHERE LOWER(email) = ?",
            (email,),
        )
        if existing_email:
            raise ValueError("Email already exists.")

        if role not in {"USER", "ADMIN", "MANAGER", "OWNER"}:
            raise ValueError("Invalid user role.")

        if status not in {"ACTIVE", "INACTIVE", "BLOCKED", "DELETED"}:
            raise ValueError("Invalid user status.")

        if user_id:
            final_user_id = user_id.strip().upper()
            if not re.fullmatch(r"USR-[0-9A-F]{16}", final_user_id):
                raise ValueError("User ID must use the permanent format USR- followed by 16 hexadecimal characters.")
            if self.get_user(final_user_id):
                raise ValueError("User ID already exists.")
        else:
            for _ in range(100):
                final_user_id = self._generate_user_id()
                if self.get_user(final_user_id) is None:
                    break
            else:
                raise RuntimeError("Unable to generate a unique User ID after 100 attempts.")

        user = User(
            user_id=final_user_id,
            full_name=full_name,
            email=email,
            username=username,
            phone=phone,
            phone_no=phone_no,
            mobile_no=mobile_no,
            whatsapp_no=whatsapp_no,
            role=role,
            status=status,
        )

        user._password_hash = self._hash_password(password)
        return user

    def save_user(self, user: User):
        """Persist a new user."""
        password_hash = getattr(user, "_password_hash", None)

        if not password_hash:
            raise ValueError("Password hash is missing.")

        self.database.execute(
            """
            INSERT INTO users (
                user_id, full_name, username, email, phone,
                password, password_hash, role, status,
                phone_no, mobile_no, whatsapp_no
            )
            VALUES (?, ?, ?, ?, ?, NULL, ?, ?, ?, ?, ?, ?)
            """,
            (
                user.user_id,
                user.full_name,
                user.username,
                user.email,
                user.phone,
                password_hash,
                user.role,
                user.status,
                user.phone_no,
                user.mobile_no,
                user.whatsapp_no,
            ),
        )
        return user

    def get_user(self, user_id: str) -> Optional[User]:
        """Get a user by ID."""
        row = self.database.fetchone(
            "SELECT * FROM users WHERE user_id = ?",
            (user_id,),
        )
        return self._row_to_user(row)

    @staticmethod
    def _row_to_user(row) -> Optional[User]:
        """Convert a database row into a User object."""
        if row is None:
            return None

        keys = row.keys()
        return User(
            user_id=row["user_id"],
            full_name=row["full_name"],
            email=row["email"],
            username=row["username"] or "",
            phone=row["phone"] or "",
            phone_no=row["phone_no"] if "phone_no" in keys else "",
            mobile_no=row["mobile_no"] if "mobile_no" in keys else "",
            whatsapp_no=row["whatsapp_no"] if "whatsapp_no" in keys else "",
            role=row["role"],
            status=row["status"],
        )

    def update_user(
        self,
        user_id: str,
        full_name: Optional[str] = None,
        username: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        password: Optional[str] = None,
        role: Optional[str] = None,
        status: Optional[str] = None,
        phone_no: Optional[str] = None,
        mobile_no: Optional[str] = None,
        whatsapp_no: Optional[str] = None,
    ) -> Optional[User]:
        """Update supplied user fields."""
        current = self.get_user(user_id)
        if current is None:
            return None

        new_full_name = full_name.strip() if full_name is not None else current.full_name
        if username is not None and username.strip() != current.username:
            raise ValueError("Use update_verified_identifiers(); username changes require a verified identity-change receipt.")
        if email is not None and email.strip().lower() != current.email.strip().lower():
            raise ValueError("Use update_verified_identifiers(); email changes require verification of the new email address.")

        new_username = current.username
        new_email = current.email
        new_phone = phone.strip() if phone is not None else current.phone
        new_phone_no = phone_no.strip() if phone_no is not None else current.phone_no
        new_mobile_no = mobile_no.strip() if mobile_no is not None else current.mobile_no
        new_whatsapp_no = (
            whatsapp_no.strip() if whatsapp_no is not None else current.whatsapp_no
        )
        new_role = role.strip().upper() if role is not None else current.role
        new_status = status.strip().upper() if status is not None else current.status

        if not new_full_name:
            raise ValueError("Full name cannot be empty.")
        if not new_username:
            raise ValueError("Username cannot be empty.")
        if not new_email:
            raise ValueError("Email cannot be empty.")

        if new_role not in {"USER", "ADMIN", "MANAGER", "OWNER"}:
            raise ValueError("Invalid user role.")

        if new_status not in {"ACTIVE", "INACTIVE", "BLOCKED", "DELETED"}:
            raise ValueError("Invalid user status.")


        self.database.execute(
            """
            UPDATE users
            SET full_name = ?, username = ?, email = ?, phone = ?,
                phone_no = ?, mobile_no = ?, whatsapp_no = ?,
                role = ?, status = ?
            WHERE user_id = ?
            """,
            (
                new_full_name,
                new_username,
                new_email,
                new_phone,
                new_phone_no,
                new_mobile_no,
                new_whatsapp_no,
                new_role,
                new_status,
                user_id,
            ),
        )

        if password is not None:
            if not password:
                raise ValueError("Password cannot be empty.")

            self.database.execute(
                """
                UPDATE users
                SET password_hash = ?, password = NULL
                WHERE user_id = ?
                """,
                (self._hash_password(password), user_id),
            )

        return self.get_user(user_id)

    def update_verified_identifiers(
        self,
        user_id: str,
        *,
        verification_receipt: str,
        username: Optional[str] = None,
        email: Optional[str] = None,
    ) -> Optional[User]:
        """Change username/email only after an injected verifier validates a one-time receipt.

        The verifier contract is:
            verifier(user_id, identifier_changes, verification_receipt) -> True
        It must validate ownership, expiry, one-time use, intended new values,
        and the required channel proof. Missing/ambiguous verification fails closed.
        The receipt must never be logged or persisted by this service.
        """
        current = self.get_user(user_id)
        if current is None:
            return None

        if not verification_receipt or self.identifier_verifier is None:
            raise PermissionError(
                "Identifier changes are disabled until the contact-verification service is connected."
            )

        changes = {}
        if username is not None:
            value = username.strip()
            if not value:
                raise ValueError("Username cannot be empty.")
            if len(value) < 3 or len(value) > 50:
                raise ValueError("Username must contain 3 to 50 characters.")
            if not re.fullmatch(r"[A-Za-z0-9._]+", value):
                raise ValueError("Username may contain only letters, numbers, dots, and underscores.")
            changes["username"] = value

        if email is not None:
            value = email.strip().lower()
            if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
                raise ValueError("Invalid email address.")
            changes["email"] = value

        if not changes:
            raise ValueError("Provide a new username or email address.")

        if "username" in changes:
            existing = self.database.fetchone(
                "SELECT user_id FROM users WHERE LOWER(username) = LOWER(?) AND user_id != ? LIMIT 1",
                (changes["username"], user_id),
            )
            if existing:
                raise ValueError("Username already exists.")

        if "email" in changes:
            existing = self.database.fetchone(
                "SELECT user_id FROM users WHERE LOWER(email) = ? AND user_id != ? LIMIT 1",
                (changes["email"], user_id),
            )
            if existing:
                raise ValueError("Email already exists.")

        assignments = []
        values = []
        for field_name, value in changes.items():
            assignments.append(f"{field_name} = ?")
            values.append(value)
        values.append(user_id)

        # Receipt consumption and identifier update must share one database
        # transaction; otherwise a failed update could burn a valid receipt.
        self.database.begin()
        try:
            if not self.identifier_verifier(user_id, changes.copy(), verification_receipt):
                raise PermissionError("The identity-change verification receipt is invalid, expired, or already used.")
            self.database.execute(
                f"UPDATE users SET {', '.join(assignments)} WHERE user_id = ?",
                tuple(values),
            )
            self.database.commit()
        except Exception:
            self.database.rollback()
            raise
        return self.get_user(user_id)

    def delete_user(self, user_id: str) -> bool:
        """Delete a user permanently."""
        if self.get_user(user_id) is None:
            return False

        self.database.execute(
            "DELETE FROM users WHERE user_id = ?",
            (user_id,),
        )
        return True

    def get_all_users(self) -> list[User]:
        """Return all users."""
        rows = self.database.fetchall(
            "SELECT * FROM users ORDER BY rowid DESC"
        )
        return [self._row_to_user(row) for row in rows]

    def search_user_by_username(self, username: str) -> Optional[User]:
        """Find a user by exact username."""
        row = self.database.fetchone(
            "SELECT * FROM users WHERE username = ?",
            (username,),
        )
        return self._row_to_user(row)

    def search_user_by_email(self, email: str) -> Optional[User]:
        """Find a user by email address."""
        row = self.database.fetchone(
            "SELECT * FROM users WHERE LOWER(email) = ?",
            (email.strip().lower(),),
        )
        return self._row_to_user(row)

    def verify_user_password(self, username: str, password: str) -> bool:
        """Verify a user's password."""
        row = self.database.fetchone(
            """
            SELECT password_hash, status
            FROM users
            WHERE username = ?
            """,
            (username,),
        )

        if row is None or row["status"] != "ACTIVE":
            return False

        stored_hash = row["password_hash"]
        if not stored_hash:
            return False

        return self._verify_password_hash(password, stored_hash)


__all__ = ["UserService"]
