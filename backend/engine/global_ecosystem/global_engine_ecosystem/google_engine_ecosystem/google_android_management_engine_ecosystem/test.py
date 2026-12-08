"""Offline smoke tests for the Android Management API ENGINE namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_identity_and_pending_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["slug"], Path(__file__).resolve().parent.name.removesuffix("_engine_ecosystem"))
        self.assertIn("engine", data["ecosystem"])
        self.assertIn(data["mapping_status"], {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED", "NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"})
        self.assertIsNone(data["inventory_count"])

    def test_live_connection_is_not_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertFalse(data["execution_boundary"]["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
