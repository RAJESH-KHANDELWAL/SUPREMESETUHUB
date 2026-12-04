"""Smoke tests for the Google SERVER cross-layer index."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

try:
    from .manager import status
except ImportError:
    from manager import status

class GoogleServerIndexTest(unittest.TestCase):
    def test_scope_and_layer(self):
        scope = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(scope["layer"], "SERVER")
        self.assertEqual(status()["layer"], "SERVER")

    def test_server_count_is_repository_count(self):
        data = json.loads((ROOT / "layer_inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(data["repository_package_count"], 66)
        self.assertFalse(data["official_google_server_catalog_exists_as_this_exact_taxonomy"])

    def test_official_sources_are_google_owned(self):
        data = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        self.assertTrue(all(item["owner"] == "Google Cloud" for item in data["sources"]))

if __name__ == "__main__":
    unittest.main()
