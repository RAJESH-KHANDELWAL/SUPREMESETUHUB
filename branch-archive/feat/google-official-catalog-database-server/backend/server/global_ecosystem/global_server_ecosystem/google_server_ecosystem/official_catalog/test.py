"""Focused tests for the Google catalog server contract."""
import unittest
from .manager import GoogleOfficialCatalogServerManager

class GoogleOfficialCatalogServerManagerTest(unittest.TestCase):
    def test_describe_is_explicit_about_non_live_state(self):
        result = GoogleOfficialCatalogServerManager().describe()
        self.assertEqual(result["provider"], "GOOGLE")
        self.assertFalse(result["live_google_connection_verified"])
        self.assertFalse(result["http_server_started"])

    def test_missing_provider_returns_empty_catalog(self):
        manager = GoogleOfficialCatalogServerManager()
        self.assertEqual(manager.list_products(), [])
        self.assertEqual(manager.list_apis({"items": []}), [])

if __name__ == "__main__":
    unittest.main()
