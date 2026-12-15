"""Contract tests for Google Provider API official-data boundary."""
import json
import unittest
from pathlib import Path

from .manager import GoogleProviderAPIManager

ROOT = Path(__file__).resolve().parent


class GoogleProviderAPITest(unittest.TestCase):
    def setUp(self):
        self.manager = GoogleProviderAPIManager()

    def test_status_is_google_official_only_and_offline_by_default(self):
        status = self.manager.status()
        self.assertEqual(status["provider"], "Google")
        self.assertEqual(status["data_policy"], "GOOGLE_OFFICIAL_PUBLIC_DATA_ONLY")
        self.assertFalse(status["network_request_performed"])
        self.assertFalse(status["live_product_api_connection_verified"])

    def test_normalizes_google_discovery_directory_fields(self):
        payload = {"items": [{
            "id": "drive:v3", "name": "drive", "version": "v3",
            "title": "Drive API", "description": "Google Drive API",
            "discoveryRestUrl": "https://www.googleapis.com/discovery/v1/apis/drive/v3/rest",
            "documentationLink": "https://developers.google.com/drive/api",
            "preferred": True
        }]}
        rows = self.manager.list_apis(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["api_id"], "drive:v3")
        self.assertEqual(rows[0]["api_name"], "drive")
        self.assertEqual(rows[0]["version"], "v3")
        self.assertEqual(rows[0]["verification_status"], "OFFICIAL_DIRECTORY_ENTRY")
        self.assertFalse(rows[0]["live_connection_verified"])

    def test_duplicate_api_versions_are_removed(self):
        item = {"id": "drive:v3", "name": "drive", "version": "v3"}
        self.assertEqual(len(self.manager.list_apis({"items": [item, item]})), 1)

    def test_official_source_register_has_only_google_owned_sources(self):
        sources = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        self.assertEqual(sources["provider"], "Google")
        self.assertTrue(sources["sources"])
        for source in sources["sources"]:
            self.assertEqual(source["owner"], "Google")
            self.assertTrue(source["url"].startswith("https://"))
            self.assertIn("google", source["url"])

    def test_rejects_invalid_directory_shape(self):
        with self.assertRaises(ValueError):
            self.manager.list_apis({"items": {}})


if __name__ == "__main__":
    unittest.main()
