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

    def test_official_inventory_and_capability_documents(self):
        inventory = json.loads((PACKAGE / "official_inventory.json").read_text(encoding="utf-8"))
        capabilities = json.loads((PACKAGE / "capability_matrix.json").read_text(encoding="utf-8"))
        self.assertIn("Gmail", inventory["suite_components"])
        self.assertIn("Google Drive API", inventory["documented_api_products"])
        self.assertGreaterEqual(len(capabilities["domains"]), 5)

    def test_api_registry_separates_rest_and_mcp(self):
        data = json.loads((PACKAGE / "api_registry.json").read_text(encoding="utf-8"))
        self.assertTrue(any(item["name"] == "Gmail API" for item in data["api_surfaces"]))
        self.assertTrue(any(item["product"] == "Gmail" for item in data["mcp_servers"]))
        self.assertTrue(any("Developer Preview" in item for item in data["preview_or_limited"]))

    def test_security_boundary_is_explicit(self):
        data = json.loads((PACKAGE / "security_and_authorization.json").read_text(encoding="utf-8"))
        self.assertIn("least_privilege", [item["control"] for item in data["controls"]])
        self.assertIn("core", data["runtime_boundary"])

    def test_python_manager_reports_read_only_mode(self):
        from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_workspace_core_ecosystem import manager
        result = manager.status()
        self.assertEqual(result["manager_mode"], "READ_ONLY_METADATA")
        self.assertFalse(result["live_connection_verified"])
        self.assertGreater(result["documented_api_surface_count"], 0)
        self.assertIn("api_registry", result["metadata_documents"])

if __name__ == "__main__":
    unittest.main()
