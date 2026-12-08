import json
import unittest
from pathlib import Path

class CatalogScopeTest(unittest.TestCase):
    def test_product_identity_and_engine_scope(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["slug"], Path(__file__).resolve().parent.name.removesuffix("_engine_ecosystem"))
        self.assertTrue(isinstance(data["product"]["name"], str) and data["product"]["name"].strip())
        self.assertIn("engine", data["ecosystem"])

    def test_pending_mapping_does_not_claim_live_execution(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn(data["mapping_status"], {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED", "NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"})
        self.assertIsInstance(data["official_sources"], list)
        self.assertFalse(data["execution_boundary"]["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
