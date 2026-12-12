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


    def test_fetches_public_discovery_directory_with_injected_opener(self):
        import io
        import json
        from .manager import fetch_official_discovery_directory

        payload = {"items": [{"id": "drive:v3", "name": "drive", "version": "v3"}]}
        captured = {}

        def fake_opener(request, timeout):
            captured["url"] = request.full_url
            captured["accept"] = request.get_header("Accept")
            captured["timeout"] = timeout
            return io.BytesIO(json.dumps(payload).encode("utf-8"))

        result = fetch_official_discovery_directory(timeout_seconds=4, opener=fake_opener)
        self.assertEqual(result, payload)
        self.assertEqual(captured["url"], "https://www.googleapis.com/discovery/v1/apis")
        self.assertEqual(captured["accept"], "application/json")
        self.assertEqual(captured["timeout"], 4.0)

    def test_fetch_rejects_invalid_json_and_nonpositive_timeout(self):
        import io
        from .manager import fetch_official_discovery_directory

        with self.assertRaises(ValueError):
            fetch_official_discovery_directory(timeout_seconds=0, opener=lambda *a, **k: io.BytesIO(b"{}"))
        with self.assertRaises(ValueError):
            fetch_official_discovery_directory(opener=lambda *a, **k: io.BytesIO(b"not-json"))

    def test_fetch_rejects_oversized_directory_response(self):
        import io
        from unittest.mock import patch
        from . import manager

        with patch.object(manager, "MAX_DISCOVERY_BYTES", 4):
            with self.assertRaises(RuntimeError):
                manager.fetch_official_discovery_directory(
                    opener=lambda *a, **k: io.BytesIO(b"12345")
                )

if __name__ == "__main__":
    unittest.main()
