"""Authentication API and session regressions."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from fastapi import HTTPException

from backend.schemas.auth import AuthenticateRequest, SignInRequest, TokenRequest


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
        from backend.authentication import AuthenticationService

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
