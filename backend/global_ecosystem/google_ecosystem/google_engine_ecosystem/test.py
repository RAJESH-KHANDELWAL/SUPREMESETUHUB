"""Smoke tests for the Google ENGINE cross-layer index."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

try:
    from .manager import status
except ImportError:
    from manager import status

class GoogleEngineIndexTest(unittest.TestCase):
    def test_scope_and_layer(self):
        scope = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(scope["layer"], "ENGINE")
        self.assertEqual(status()["layer"], "ENGINE")

    def test_official_sources_are_google_owned(self):
        data = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        self.assertTrue(data["sources"])
        self.assertTrue(all(item["owner"] == "Google Cloud" for item in data["sources"]))

    def test_inventory_does_not_claim_google_private_taxonomy(self):
        data = json.loads((ROOT / "layer_inventory.json").read_text(encoding="utf-8"))
        self.assertFalse(data["official_google_engine_catalog_exists_as_this_exact_taxonomy"])
        self.assertEqual(data["repository_package_count"], 64)

if __name__ == "__main__":
    unittest.main()
