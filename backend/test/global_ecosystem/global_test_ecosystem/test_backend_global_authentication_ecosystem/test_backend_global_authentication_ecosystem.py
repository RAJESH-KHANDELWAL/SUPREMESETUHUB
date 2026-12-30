"""Regression tests for canonical authentication security."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from backend.schemas.auth import AuthenticateRequest, SignInRequest, TokenRequest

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


class AuthenticationApiTest(unittest.TestCase):
    def test_master_id_only_authentication_is_rejected(self):
        from backend.api.auth import authenticate

        with self.assertRaises(HTTPException) as error:
            authenticate(AuthenticateRequest(master_id="public-or-guessed-id"))
        self.assertEqual(error.exception.status_code, 403)
        self.assertEqual(error.exception.detail, "MASTER_ID_ONLY_AUTHENTICATION_DISABLED_USE_PASSWORD_SIGNIN")

    def test_signin_rejects_master_id_without_password(self):
        from backend.api.auth import signin

        with self.assertRaises(HTTPException) as error:
            signin(SignInRequest(master_id="public-or-guessed-id"))
        self.assertEqual(error.exception.status_code, 403)
        self.assertEqual(error.exception.detail, "PASSWORD_SIGNIN_REQUIRED")

    def test_password_session_and_logout(self):
        from backend.api.auth import controller, signin, signout, validate_token

        with TemporaryDirectory() as directory, patch.dict(
            os.environ, SUPREME_DB_PATH=str(Path(directory) / "sessions.db")
        ), patch.object(controller, "service", AuthenticationService()) as service:
            users = service.user_service
            users.save_user(users.create_user(
                "Test User", username="tester", email="tester@example.org", password="test-password"
            ))
            with self.assertRaises(HTTPException) as error:
                signin(SignInRequest(username="tester", password="incorrect"))
            self.assertEqual(error.exception.status_code, 401)

            login = signin(SignInRequest(username="tester", password="test-password"))
            request = TokenRequest(token=login["token"])
            current = validate_token(request)
            self.assertTrue(current["authenticated"])
            self.assertEqual(current["session_id"], login["session_id"])
            bearer = "Bearer " + login["token"]
            with self.assertRaises(HTTPException) as error:
                signout(TokenRequest(session_id="another-session"), bearer, current)
            self.assertEqual(error.exception.status_code, 403)
            self.assertTrue(validate_token(request)["authenticated"])
            signout(request, bearer, current)
            self.assertFalse(validate_token(request)["authenticated"])


if __name__ == "__main__":
    unittest.main()
