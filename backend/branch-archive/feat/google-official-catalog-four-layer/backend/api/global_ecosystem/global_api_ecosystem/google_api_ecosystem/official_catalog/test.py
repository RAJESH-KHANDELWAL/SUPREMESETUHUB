"""Tests for parsing Google's official API Discovery Directory."""
import unittest
from .manager import GoogleOfficialAPICatalogManager, normalize_discovery_directory

class GoogleOfficialAPICatalogTest(unittest.TestCase):
    def test_normalizes_official_directory_fields(self):
        payload = {"items": [{"id": "drive:v3", "name": "drive", "version": "v3", "title": "Drive API", "discoveryRestUrl": "https://www.googleapis.com/discovery/rest?version=v3", "documentationLink": "https://developers.google.com/drive/api", "preferred": True}]}
        rows = normalize_discovery_directory(payload)
        self.assertEqual(rows[0]["api_id"], "drive:v3")
        self.assertFalse(rows[0]["live_connection_verified"])

    def test_deduplicates_api_version_ids(self):
        item = {"id": "drive:v3", "name": "drive", "version": "v3"}
        self.assertEqual(len(normalize_discovery_directory({"items": [item, item]})), 1)

    def test_rejects_invalid_document_shape(self):
        with self.assertRaises(TypeError):
            GoogleOfficialAPICatalogManager().list_apis([])

if __name__ == "__main__":
    unittest.main()
