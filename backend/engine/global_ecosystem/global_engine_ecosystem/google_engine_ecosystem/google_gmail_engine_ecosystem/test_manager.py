import json
import unittest
from pathlib import Path


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_evidence(self):
        data = json.loads(
            Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data["product"]["name"], "Gmail")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertGreaterEqual(len(data["official_sources"]), 4)
        self.assertIn("execution_boundary", data)
        self.assertFalse(data["execution_boundary"]["live_connection_verified"])

    def test_sources_are_google_owned_and_have_evidence(self):
        data = json.loads(
            Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8")
        )
        for source in data["official_sources"]:
            self.assertEqual(source["source_owner"], "Google")
            self.assertTrue(source["url"].startswith("https://"))
            self.assertTrue(source["evidence"].strip())


if __name__ == "__main__":
    unittest.main()
