"""Offline validation for this Google SERVER namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_scope_has_product_and_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        subject = data.get("product") or data.get("domain") or {}
        self.assertTrue(subject.get("name"), "product/domain name must be recorded")
        ecosystem_values = data.get("ecosystem", [])
        if isinstance(ecosystem_values, str):
            ecosystem_values = [ecosystem_values]
        ecosystems = {str(item).strip().lower() for item in ecosystem_values}
        self.assertIn("server", ecosystems)
        self.assertTrue(data.get("official_sources"), "official source evidence must be recorded")
        self.assertTrue(data.get("mapping_status"), "technical mapping status must be explicit")
    def test_no_live_provider_access_is_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn("classification_note", data)
        self.assertIsNone(data.get("inventory_count"), "unverified component counts must remain unset")


if __name__ == "__main__":
    unittest.main()
