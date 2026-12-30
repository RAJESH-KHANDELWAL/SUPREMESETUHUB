"""Verify public authentication exports use canonical implementations."""
import unittest
from importlib import import_module
import backend.authentication as auth
from backend.authentication.global_ecosystem.global_authentication_ecosystem import authentication_connection, authentication_service, authentication_controller, authentication_manager, authentication_model, manager, model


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

    def test_legacy_imports_use_canonical_classes(self):
        for name, expected in (
            ("auth_connection", authentication_connection.AuthenticationConnection),
            ("auth_controller", authentication_controller.AuthenticationController),
            ("auth_manager", authentication_manager.AuthenticationManager),
            ("auth_model", authentication_model.AuthenticationInfo),
            ("auth_service", authentication_service.AuthenticationService),
            ("models", model.Credential),
        ):
            with self.subTest(module=name):
                module = import_module(f"backend.authentication.{name}")
                self.assertIs(getattr(module, expected.__name__), expected)


if __name__ == "__main__":
    unittest.main()
