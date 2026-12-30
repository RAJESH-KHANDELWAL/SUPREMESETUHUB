"""Verify public authentication exports use canonical implementations."""
import unittest
import backend.authentication as auth
from backend.authentication.global_ecosystem.global_authentication_ecosystem import authentication_service, authentication_controller, authentication_manager, authentication_model, manager, model


class AuthenticationPackageTest(unittest.TestCase):
    def test_canonical_exports(self):
        for actual, expected in (
            (auth.AuthenticationService, authentication_service.AuthenticationService),
            (auth.AuthenticationController, authentication_controller.AuthenticationController),
            (auth.LoginAuthenticationManager, authentication_manager.AuthenticationManager),
            (auth.AuthenticationInfo, authentication_model.AuthenticationInfo),
            (auth.AuthenticationManager, manager.AuthenticationManager),
            (auth.Credential, model.Credential),
        ):
            self.assertIs(actual, expected)


if __name__ == "__main__":
    unittest.main()
