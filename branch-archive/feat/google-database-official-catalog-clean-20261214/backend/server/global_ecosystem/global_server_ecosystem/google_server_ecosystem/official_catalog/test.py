"""Focused offline tests for the Google official catalog server contract."""

import unittest

from .manager import GoogleOfficialCatalogServerManager


class FakeCatalogProvider:
    def list_products(self):
        return [{"name": "Drive"}]

    def list_apis(self, discovery_document):
        return discovery_document.get("items", [])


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

    def test_injected_provider_lists_products(self):
        manager = GoogleOfficialCatalogServerManager(FakeCatalogProvider())
        self.assertEqual(manager.list_products(), [{"name": "Drive"}])

    def test_injected_provider_lists_supplied_discovery_document(self):
        manager = GoogleOfficialCatalogServerManager(FakeCatalogProvider())
        document = {"items": [{"name": "drive", "version": "v3"}]}
        self.assertEqual(manager.list_apis(document), document["items"])

    def test_api_listing_requires_discovery_document(self):
        manager = GoogleOfficialCatalogServerManager(FakeCatalogProvider())
        self.assertEqual(manager.list_apis(), [])


if __name__ == "__main__":
    unittest.main()
