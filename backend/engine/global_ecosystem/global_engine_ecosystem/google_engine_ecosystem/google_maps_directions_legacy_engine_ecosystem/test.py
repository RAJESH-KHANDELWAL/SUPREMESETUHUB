"""Offline smoke tests for the Google Maps Directions (legacy) ENGINE namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_identity_and_pending_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["slug"], "google_maps_directions_legacy")
        self.assertIn("engine", data["ecosystem"])
        self.assertEqual(data["mapping_status"], "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED")
        self.assertIsNone(data["inventory_count"])

    def test_live_connection_is_not_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertFalse(data["execution_boundary"]["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
