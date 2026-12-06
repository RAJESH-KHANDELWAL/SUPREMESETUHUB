import json
import unittest
from pathlib import Path

class CatalogScopeTest(unittest.TestCase):
    def test_product_identity_and_engine_scope(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["slug"], "google_play_console_reporting")
        self.assertEqual(data["product"]["name"], "Google Play Console Reporting")
        self.assertIn("engine", data["ecosystem"])

    def test_pending_mapping_does_not_claim_live_execution(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["mapping_status"], "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED")
        self.assertEqual(data["official_sources"], [])
        self.assertFalse(data["execution_boundary"]["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
