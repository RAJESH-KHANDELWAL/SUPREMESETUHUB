"""Contract tests for the Google STORAGE provider-layer index."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class GoogleStorageIndexTest(unittest.TestCase):
    def test_inventory_scope_and_canonical_path(self):
        data = json.loads((ROOT / "layer_inventory.json").read_text(encoding="utf-8"))
        self.assertEqual(data["provider"], "Google")
        self.assertEqual(data["layer"], "STORAGE")
        self.assertEqual(data["canonical_implementation_path"], "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/")
        self.assertFalse(data["official_google_taxonomy"])

    def test_official_sources_are_explicit_and_google_owned(self):
        data = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        self.assertEqual(data["layer"], "STORAGE")
        self.assertTrue(data["sources"])
        self.assertTrue(all(item["owner"] == "Google" for item in data["sources"]))
        self.assertTrue(all(item["url"].startswith("https://") for item in data["sources"]))

if __name__ == "__main__":
    unittest.main()
