"""Offline Adobe API contract validation; no credentials or network calls required."""
import json
import unittest
from pathlib import Path

class ApiContractTests(unittest.TestCase):
    def setUp(self):
        self.contract = json.loads((Path(__file__).parents[1] / "api_contract.json").read_text(encoding="utf-8"))

    def test_provider_and_readiness_are_truthful(self):
        self.assertEqual(self.contract["provider"], "adobe")
        self.assertFalse(self.contract["live_connection_verified"])
        self.assertFalse(self.contract["entitlement_verified"])
        self.assertIn("endpoint_catalog_status", self.contract)

    def test_endpoint_entries_are_traceable(self):
        catalog = self.contract["endpoint_catalog"]
        self.assertIsInstance(catalog, list)
        for endpoint in catalog:
            self.assertIn(endpoint["method"], {"GET", "POST", "PUT", "PATCH", "DELETE"})
            self.assertTrue(endpoint["path"].startswith("/"))
            self.assertTrue(endpoint["source_url"].startswith(("https://developer.adobe.com/", "https://experienceleague.adobe.com/")))
            self.assertIs(endpoint["verified_against_official_docs"], True)
        if not catalog:
            self.assertTrue(self.contract["endpoint_catalog_status"].startswith("BLOCKED_"))

if __name__ == "__main__":
    unittest.main()
