import json
import unittest
from pathlib import Path

from .manager import get_manager


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_mapping(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["name"], "Google Drive")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertEqual(data["official_api"]["version"], "v3")
        self.assertIn("files", data["documented_resources"])
        self.assertFalse(data["live_connection_verified"])
        self.assertEqual(data["ecosystem"], ["api"])

    def test_manager_reports_verified_api_and_limited_adapter_scope(self):
        manager = get_manager()
        self.assertTrue(manager.is_implementable())
        status = manager.status()
        self.assertEqual(status["api_status"], "VERIFIED_OFFICIAL_API")
        self.assertEqual(status["implementation_status"], "SHARED_REST_TRANSPORT_ADAPTER_AVAILABLE")
        self.assertFalse(status["live_connection_verified"])
        self.assertEqual(status["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
