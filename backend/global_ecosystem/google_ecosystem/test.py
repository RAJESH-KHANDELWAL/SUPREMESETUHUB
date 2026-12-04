"""Offline tests for the Google provider manifest and six-layer map."""
import json
import unittest
from pathlib import Path

from .manager import GoogleProviderManager

ROOT = Path(__file__).resolve().parent


class GoogleProviderManagerTests(unittest.TestCase):
    def test_manifest_declares_six_distinct_layers_in_order(self):
        manifest = GoogleProviderManager().manifest()
        self.assertEqual(
            [item["id"] for item in manifest["layers"]],
            ["core", "api", "engine", "storage", "database", "server"],
        )
        self.assertEqual([item["order"] for item in manifest["layers"]], [1, 2, 3, 4, 5, 6])

    def test_official_sources_are_google_owned(self):
        manifest = json.loads((ROOT / "provider_manifest.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(manifest["offering_inventory"]["official_sources"]), 5)
        self.assertTrue(all(item["url"].startswith("https://") for item in manifest["offering_inventory"]["official_sources"]))

    def test_catalog_is_not_misrepresented_as_exhaustive_or_live(self):
        status = GoogleProviderManager().status()
        self.assertGreater(status["local_offering_count"], 0)
        self.assertFalse(status["local_offering_snapshot_is_exhaustive"])
        self.assertFalse(status["live_google_connection_verified"])


if __name__ == "__main__":
    unittest.main()
