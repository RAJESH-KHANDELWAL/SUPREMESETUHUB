"""Regression tests for canonical authentication security."""
import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from datetime import datetime, timedelta, timezone

from backend.authentication.global_ecosystem.global_authentication_ecosystem.authentication_service import AuthenticationService


class AuthenticationSecurityTest(unittest.TestCase):
    def setUp(self):
        self.service = AuthenticationService.__new__(AuthenticationService)
        self.service.user_service = Mock()
        self.service.identity_service = Mock()
        self.service.database_service = Mock()
        self.service.database_service.fetchone.return_value = {
            "session_id": "test-session", "username": "test-user",
            "status": "ACTIVE", "revoked_at": None,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "expires_at": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat(),
        }

    def test_master_id_is_not_a_credential(self):
        self.assertFalse(self.service.authenticate("test-id")["authenticated"])
        self.assertFalse(self.service.sign_in(master_id="test-id")["authenticated"])

    def test_expired_session_denied(self):
        session = self.service.database_service.fetchone.return_value
        session["expires_at"] = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()
        self.assertFalse(self.service.validate_token("test-token")["authenticated"])
        update = self.service.database_service.execute.call_args.args[1]
        self.assertEqual(update[0], "EXPIRED")
        self.assertEqual(update[-1], self.service.hash_token("test-token"))

    def test_inactive_user_token_denied(self):
        self.service.user_service.search_user_by_username.return_value = SimpleNamespace(status="DISABLED")
        self.assertFalse(self.service.validate_token("test-token")["authenticated"])

    def test_missing_user_token_denied(self):
        self.service.user_service.search_user_by_username.return_value = None
        self.assertFalse(self.service.validate_token("test-token")["authenticated"])

    def test_inactive_identity_token_denied(self):
        self.service.user_service.search_user_by_username.return_value = SimpleNamespace(status="ACTIVE")
        self.service.identity_service.search_identity.return_value = SimpleNamespace(status="DISABLED")
        self.assertFalse(self.service.validate_token("test-token")["authenticated"])


if __name__ == "__main__":
    unittest.main()
