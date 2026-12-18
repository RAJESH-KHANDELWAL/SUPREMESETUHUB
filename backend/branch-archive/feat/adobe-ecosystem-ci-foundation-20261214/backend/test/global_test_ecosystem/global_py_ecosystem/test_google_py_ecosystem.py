"""Regression tests for the Google Python ecosystem boundary."""
import unittest

from backend.py.global_ecosystem.global_py_ecosystem.google_py_ecosystem import get_manager


class GooglePythonEcosystemTests(unittest.TestCase):
    def test_offline_inventory_is_safe(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["live_google_connection_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_inventory_has_expected_sdk_signals(self):
        inventory = get_manager().inventory()
        self.assertIn("google-api-python-client", inventory["packages"])
        self.assertEqual(inventory["package_count"], len(inventory["packages"]))


if __name__ == "__main__":
    unittest.main()
