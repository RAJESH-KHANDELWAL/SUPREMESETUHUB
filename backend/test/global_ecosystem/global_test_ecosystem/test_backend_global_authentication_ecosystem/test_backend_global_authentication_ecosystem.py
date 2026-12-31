"""Regression tests for canonical authentication security."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from datetime import datetime, timedelta, timezone

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from backend.schema.global_ecosystem.global_schema_ecosystem.auth import AuthenticateRequest, SignInRequest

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

    def test_inactive_identity_cannot_create_session(self):
        self.service.user_service.search_user_by_username.return_value = SimpleNamespace(
            status="ACTIVE", full_name="Test User", username="test-user",
            email="tester@example.org", phone="",
        )
        self.service.user_service.verify_user_password.return_value = True
        self.service.identity_service.search_identity.return_value = SimpleNamespace(
            status="DISABLED", master_id="test-id", identity_id="test-identity", supreme_id=""
        )
        result = self.service.sign_in_with_password("test-user", "test-password")
        self.assertIsInstance(result, dict)
        self.assertFalse(result["authenticated"])
        self.service.database_service.execute.assert_not_called()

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
        from backend.api.auth import controller, router
        from backend.authentication import UserController
        from backend.security import dependencies

        with TemporaryDirectory() as directory, patch.dict(
            os.environ, SUPREME_DB_PATH=str(Path(directory) / "sessions.db")
        ), patch.object(controller, "service", AuthenticationService()) as service, patch.object(
            dependencies, "_authentication_service", service
        ), patch.object(dependencies, "_user_controller", UserController()):
            users = service.user_service
            users.save_user(users.create_user(
                "Test User", username="tester", email="tester@example.org", password="test-password"
            ))
            app = FastAPI()
            app.include_router(router)
            with TestClient(app) as client:
                credentials = {"username": "tester", "password": "test-password"}
                wrong = client.post("/auth/sign-in", json={**credentials, "password": "incorrect"})
                self.assertEqual(wrong.status_code, 401)
                self.assertEqual(client.post("/auth/sign-in", json={
                    "master_id": "public-or-guessed-id"
                }).status_code, 403)

                login = client.post("/auth/sign-in", json=credentials)
                self.assertEqual(login.status_code, 200)
                self.assertTrue(login.json()["authenticated"])
                token = login.json()["token"]
                session_id = login.json()["session_id"]
                headers = {"Authorization": "Bearer " + token}
                request = {"token": token}

                def validate(value):
                    response = client.post("/auth/validate", json={"token": value})
                    self.assertEqual(response.status_code, 200)
                    return response.json()

                current = validate(token)
                self.assertTrue(current["authenticated"])
                self.assertEqual(current["session_id"], session_id)

                # A real second session must survive any attempt to revoke it
                # using the first session's Bearer token.
                other = client.post("/auth/sign-in", json=credentials)
                self.assertEqual(other.status_code, 200)
                other_token = other.json()["token"]
                other_id = other.json()["session_id"]
                self.assertNotEqual(session_id, other_id)
                self.assertTrue(validate(other_token)["authenticated"])

                self.assertEqual(client.post("/auth/sign-out", json=request).status_code, 401)
                self.assertEqual(client.post(
                    "/auth/sign-out", headers=headers, json={"session_id": other_id}
                ).status_code, 403)
                self.assertEqual(client.post(
                    "/auth/sign-out", headers=headers, json={"token": other_token}
                ).status_code, 403)
                self.assertTrue(validate(token)["authenticated"])
                self.assertTrue(validate(other_token)["authenticated"])

                self.assertEqual(client.post(
                    "/auth/sign-out", headers=headers, json=request
                ).status_code, 200)
                self.assertFalse(validate(token)["authenticated"])
                self.assertTrue(validate(other_token)["authenticated"])
                self.assertEqual(client.post(
                    "/auth/sign-out", headers=headers, json=request
                ).status_code, 401)


if __name__ == "__main__":
    unittest.main()
