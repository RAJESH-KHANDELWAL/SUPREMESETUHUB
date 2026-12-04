"""Offline structural contracts for the Communication CORE/API ecosystem."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core/global_ecosystem/global_core_ecosystem/global_communication_core_ecosystem"
API = ROOT / "api/global_ecosystem/global_api_ecosystem/global_communication_api_ecosystem"
CORE_MODULES = ["taxonomy","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
API_MODULES = ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
class CommunicationRegistryContracts(unittest.TestCase):
    def test_core_provider_and_domain_counts(self):
        providers = json.loads((CORE / "provider_directory_registry.json").read_text(encoding="utf-8"))
        domains = json.loads((CORE / "communication_domain_registry.json").read_text(encoding="utf-8"))
        self.assertEqual(providers["provider_count"], len(providers["providers"]))
        self.assertEqual(domains["domain_count"], len(domains["domains"]))
        self.assertEqual(providers["provider_count"], 95)
        self.assertEqual(domains["domain_count"], 28)
    def test_all_provider_core_packages_have_google_standard_structure(self):
        providers = json.loads((CORE / "provider_directory_registry.json").read_text(encoding="utf-8"))["providers"]
        for provider in providers:
            package = CORE / f'{provider["id"]}_communication_core_ecosystem'
            self.assertTrue((package / "provider.json").is_file(), provider["id"])
            self.assertTrue((package / "manager.py").is_file(), provider["id"])
            self.assertTrue((package / "manager.php").is_file(), provider["id"])
            for module in CORE_MODULES:
                module_dir = package / "modules" / module
                self.assertTrue((module_dir / "module.json").is_file(), f'{provider["id"]}:{module}')
                self.assertTrue((module_dir / "manager.py").is_file(), f'{provider["id"]}:{module}')
                self.assertTrue((module_dir / "manager.php").is_file(), f'{provider["id"]}:{module}')
    def test_api_registry_and_all_provider_packages_align_to_core(self):
        core = json.loads((CORE / "provider_directory_registry.json").read_text(encoding="utf-8"))
        api = json.loads((API / "official_api_registry.json").read_text(encoding="utf-8"))
        self.assertEqual({p["id"] for p in core["providers"]}, {p["provider_id"] for p in api["providers"]})
        self.assertEqual(api["provider_reference_count"], len(api["providers"]))
        self.assertEqual(api["api_coverage_policy"]["live_integrations_verified"], 0)
        for provider in api["providers"]:
            package = API / f'{provider["provider_id"]}_communication_api_ecosystem'
            self.assertTrue((package / "provider.json").is_file(), provider["provider_id"])
            self.assertTrue((package / "manager.py").is_file(), provider["provider_id"])
            self.assertTrue((package / "manager.php").is_file(), provider["provider_id"])
            for module in API_MODULES:
                module_dir = package / "modules" / module
                self.assertTrue((module_dir / "module.json").is_file(), f'{provider["provider_id"]}:{module}')
                self.assertTrue((module_dir / "manager.py").is_file(), f'{provider["provider_id"]}:{module}')
                self.assertTrue((module_dir / "manager.php").is_file(), f'{provider["provider_id"]}:{module}')
        self.assertTrue(all(p["integration_status"] == "NOT_CONFIGURED" for p in api["providers"]))
if __name__ == "__main__": unittest.main()
