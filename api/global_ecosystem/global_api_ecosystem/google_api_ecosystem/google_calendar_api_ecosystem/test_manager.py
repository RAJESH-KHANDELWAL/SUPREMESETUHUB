import json
import unittest
from pathlib import Path

from .manager import GoogleProductAPIManager


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_evidence(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["name"], "Google Calendar")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertEqual(data["inventory_count"], 8)
        self.assertEqual(len(data["official_sources"]), 3)
        self.assertTrue(all(source["url"].startswith("https://developers.google.com/") for source in data["official_sources"]))

    def test_api_manager_reports_official_contract_without_live_connection(self):
        status = GoogleProductAPIManager().status()
        self.assertEqual(status["api_status"], "VERIFIED_OFFICIAL_API")
        self.assertEqual(len(status["documented_resource_groups"]), 8)
        self.assertTrue(GoogleProductAPIManager().is_implementable())
        self.assertFalse(status["live_connection_verified"])
        self.assertEqual(status["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
