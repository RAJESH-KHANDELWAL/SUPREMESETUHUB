import json
import unittest
from pathlib import Path


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_evidence(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["name"], "Google Drive")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertGreaterEqual(len(data["official_sources"]), 3)
        for source in data["official_sources"]:
            self.assertTrue(source["url"].startswith("https://"))
            self.assertEqual(source["source_owner"], "Google")
            self.assertTrue(source["evidence"].strip())

    def test_execution_boundary_does_not_claim_live_access(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        boundary = data["execution_boundary"]
        self.assertEqual(boundary["adapter_status"], "INJECTABLE_HANDLER_NOT_CONFIGURED")
        self.assertFalse(boundary["live_connection_verified"])


if __name__ == "__main__":
    unittest.main()
