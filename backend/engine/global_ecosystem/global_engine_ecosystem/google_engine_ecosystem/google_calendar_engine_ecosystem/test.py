"""Offline validation for this Google ENGINE namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_scope_has_product_and_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data.get("product", {}).get("name"))
        self.assertIn("engine", data.get("ecosystem", []))
        self.assertTrue(data.get("official_sources"), "official source evidence must be recorded")
        self.assertEqual(data.get("mapping_status"), "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")

    def test_resource_count_is_explicitly_documented_not_an_engine_component_count(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data.get("inventory_count"), 8)
        note = data.get("count_note", "")
        self.assertIn("official API reference resource groups", note)
        self.assertIn("not a count of engine components", note)

    def test_no_live_provider_access_is_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn("classification_note", data)
        self.assertNotIn("live_connection_verified", data)
        self.assertNotIn("live_integration_verified", data)


if __name__ == "__main__":
    unittest.main()
