"""Structural tests for the Global AI API official inventory."""
import json
import unittest
from pathlib import Path
from backend.api.global_ecosystem.global_api_ecosystem.global_ai_api_ecosystem.catalog import PROVIDERS
from backend.api.global_ecosystem.global_api_ecosystem.global_ai_api_ecosystem.manager import get_manager
class OfficialProviderInventoryTests(unittest.TestCase):
    def test_inventory_has_22_unique_documented_providers(self):
        self.assertEqual(len(PROVIDERS),22)
        ids=[x["provider_id"] for x in PROVIDERS]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all(x["official_docs_url"].startswith("https://") for x in PROVIDERS))
        self.assertTrue(all(x["live_connection_verified"] is False and x["api_transport_implemented"] is False for x in PROVIDERS))
    def test_manager_is_metadata_only(self):
        manager=get_manager()
        self.assertEqual(manager.status()["provider_count"],len(PROVIDERS))
        self.assertEqual(manager.health()["connected_provider_count"],0)
        self.assertFalse(manager.health()["runtime_execution_enabled"])
        self.assertIsNotNone(manager.get_provider("openai"))
        self.assertIsNone(manager.get_provider("unknown"))
    def test_each_provider_has_python_and_php_package_managers(self):
        repository_root = Path(__file__).resolve().parents[6]
        for provider in PROVIDERS:
            package = repository_root / provider["package_path"]
            self.assertTrue(package.is_dir(), provider["provider_id"])
            self.assertTrue((package / "manager.py").is_file(), provider["provider_id"])
            self.assertTrue((package / "manager.php").is_file(), provider["provider_id"])
    def test_api_registry_exposes_the_core_40_domain_taxonomy(self):
        from backend.api.global_ecosystem.global_api_ecosystem.global_ai_api_ecosystem.registry_service import AIRegistryAPIService
        result = AIRegistryAPIService().list_domains()
        self.assertEqual(result["domain_count"], 40)
        self.assertEqual(len(result["domains"]), 40)
        self.assertIn("runtime_scope_catalog", result)
    def test_candidates_are_not_counted(self):
        path=Path(__file__).parents[1]/"official_provider_inventory.json"
        data=json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["confirmed_provider_count"],22)
        self.assertTrue(all(not x["included_in_confirmed_provider_count"] for x in data["additional_candidates"]))
if __name__=="__main__": unittest.main()
