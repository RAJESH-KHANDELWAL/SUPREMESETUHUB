"""Verify public authentication exports use canonical implementations."""
import unittest
import backend.authentication as auth
from backend.authentication.global_ecosystem.global_authentication_ecosystem import auth_service, auth_controller, auth_manager, auth_model, manager, models


class AuthenticationPackageTest(unittest.TestCase):
    def test_canonical_exports(self):
        for actual, expected in (
            (auth.AuthenticationService, auth_service.AuthenticationService),
            (auth.AuthenticationController, auth_controller.AuthenticationController),
            (auth.LoginAuthenticationManager, auth_manager.AuthenticationManager),
            (auth.AuthenticationInfo, auth_model.AuthenticationInfo),
            (auth.AuthenticationManager, manager.AuthenticationManager),
            (auth.Credential, models.Credential),
        ):
            self.assertIs(actual, expected)


if __name__ == "__main__":
    unittest.main()
