"""Unit tests for contact verification and one-time identity receipts."""

import os
import tempfile
import unittest

from backend.database.service import DatabaseService
from backend.contact_verification.global_ecosystem.global_contact_verification_ecosystem.service import (
    ContactVerificationService,
)


class ContactVerificationServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database = DatabaseService(
            db_path=os.path.join(self.temp_dir.name, "test.db")
        )
        self.database.initialize()
        self.database.execute(
            "CREATE TABLE users (user_id TEXT PRIMARY KEY)"
        )
        self.database.execute(
            "INSERT INTO users (user_id) VALUES (?)",
            ("USR-0123456789ABCDEF",),
        )
        self.deliveries = []

        def delivery_adapter(channel, target, otp):
            self.deliveries.append((channel, target, otp))

        self.service = ContactVerificationService(
            database_service=self.database,
            delivery_adapter=delivery_adapter,
            pepper="unit-test-pepper-that-is-at-least-32-characters",
        )

    def tearDown(self):
        self.database.close()
        self.temp_dir.cleanup()

    def issue_email_change(self):
        target = "new-address@example.com"
        result = self.service.issue_challenge(
            "USR-0123456789ABCDEF",
            channel="EMAIL",
            target=target,
            purpose="IDENTITY_CHANGE",
            identity_changes={"email": target},
        )
        return result, self.deliveries[-1][2]

    def test_new_email_must_be_verified_at_exact_target(self):
        with self.assertRaises(ValueError):
            self.service.issue_challenge(
                "USR-0123456789ABCDEF",
                channel="EMAIL",
                target="attacker@example.com",
                purpose="IDENTITY_CHANGE",
                identity_changes={"email": "new-address@example.com"},
            )

    def test_receipt_is_user_and_value_bound_and_single_use(self):
        challenge, otp = self.issue_email_change()
        verified = self.service.verify_otp(
            "USR-0123456789ABCDEF", challenge["challenge_id"], otp
        )
        receipt = verified["receipt"]

        self.assertFalse(
            self.service.verify_identity_change_receipt(
                "USR-FFFFFFFFFFFFFFFF",
                {"email": "new-address@example.com"},
                receipt,
            )
        )
        self.assertFalse(
            self.service.verify_identity_change_receipt(
                "USR-0123456789ABCDEF",
                {"email": "other@example.com"},
                receipt,
            )
        )
        self.assertTrue(
            self.service.verify_identity_change_receipt(
                "USR-0123456789ABCDEF",
                {"email": "new-address@example.com"},
                receipt,
            )
        )
        self.assertFalse(
            self.service.verify_identity_change_receipt(
                "USR-0123456789ABCDEF",
                {"email": "new-address@example.com"},
                receipt,
            )
        )

    def test_wrong_otp_locks_after_five_attempts(self):
        challenge, _otp = self.issue_email_change()
        for _ in range(self.service.MAX_ATTEMPTS):
            with self.assertRaises(PermissionError):
                self.service.verify_otp(
                    "USR-0123456789ABCDEF",
                    challenge["challenge_id"],
                    "000000",
                )
        with self.assertRaises(PermissionError):
            self.service.verify_otp(
                "USR-0123456789ABCDEF",
                challenge["challenge_id"],
                "000000",
            )

    def test_challenge_cannot_be_verified_twice(self):
        challenge, otp = self.issue_email_change()
        self.service.verify_otp(
            "USR-0123456789ABCDEF", challenge["challenge_id"], otp
        )
        with self.assertRaises(PermissionError):
            self.service.verify_otp(
                "USR-0123456789ABCDEF", challenge["challenge_id"], otp
            )


if __name__ == "__main__":
    unittest.main()
