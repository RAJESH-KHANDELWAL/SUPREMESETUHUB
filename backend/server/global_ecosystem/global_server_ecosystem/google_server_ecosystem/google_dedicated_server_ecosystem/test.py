"""Offline validation for this Google SERVER namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_scope_has_domain_and_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data.get("domain", {}).get("name"))
        self.assertIn("SERVER", [str(item).upper() for item in data.get("ecosystem", [])])
        self.assertTrue(data.get("official_sources"), "official source evidence must be recorded")
        self.assertTrue(data.get("mapping_status"), "technical mapping status must be explicit")

    def test_no_live_provider_access_is_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn("classification_note", data)
        self.assertIsNone(data.get("inventory_count"), "unverified component counts must remain unset")


if __name__ == "__main__":
    unittest.main()
