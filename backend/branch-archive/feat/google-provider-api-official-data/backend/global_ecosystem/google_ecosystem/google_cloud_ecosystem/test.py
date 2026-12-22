"""Smoke tests for the Google Cloud cross-layer index."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

try:
    from .manager import GoogleCloudCrossLayerManager, get_catalog_scope
except ImportError:
    from manager import GoogleCloudCrossLayerManager, get_catalog_scope

class GoogleCloudIndexTest(unittest.TestCase):
    def test_three_canonical_layer_paths(self):
        result = GoogleCloudCrossLayerManager().status()
        self.assertEqual(set(result["layers"]), {"cloud", "engine", "server"})
        self.assertTrue(result["all_layer_paths_present"])
        self.assertFalse(result["live_connection_verified"])

    def test_inventory_matches_scope_and_official_sources(self):
        data = json.loads((ROOT / "layer_inventory.json").read_text(encoding="utf-8"))
        scope = get_catalog_scope()
        self.assertEqual(data["technical_views"]["cloud"]["path"], scope["layer_paths"]["cloud"])
        self.assertEqual(data["official_documentation_reference_snapshot"]["entry_count"], 188)
        self.assertEqual(data["official_documentation_reference_snapshot"]["category_count"], 14)

if __name__ == "__main__":
    unittest.main()
