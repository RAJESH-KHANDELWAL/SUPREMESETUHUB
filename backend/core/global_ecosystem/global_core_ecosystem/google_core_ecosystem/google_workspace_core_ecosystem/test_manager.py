import json
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent

class GoogleWorkspaceCorePackageTest(unittest.TestCase):
    def test_manifest_identifies_workspace_suite(self):
        data = json.loads((PACKAGE / "product_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(data["provider"], "Google")
        self.assertEqual(data["product_id"], "workspace")
        self.assertFalse(data["live_connection_verified"])

    def test_catalog_declares_independent_component_packages(self):
        data = json.loads((PACKAGE / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["slug"], "workspace")
        self.assertIn("google_drive_core_ecosystem", data["related_product_packages"])
        self.assertTrue(data["official_sources"])

    def test_python_manager_reports_read_only_mode(self):
        import manager
        result = manager.status()
        self.assertEqual(result["manager_mode"], "READ_ONLY_METADATA")
        self.assertFalse(result["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
