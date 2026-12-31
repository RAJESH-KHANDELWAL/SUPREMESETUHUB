"""Offline contracts for Global Database Core and API provider packages."""
import json
from pathlib import Path
import unittest


BACKEND = Path(__file__).resolve().parents[4]
CORE = BACKEND / "core/global_ecosystem/global_core_ecosystem/global_database_core_ecosystem"
API = BACKEND / "api/global_ecosystem/global_api_ecosystem/global_database_api_ecosystem"


class GlobalDatabaseContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.core = json.loads((CORE / "provider_directory_registry.json").read_text(encoding="utf-8"))
        cls.api = json.loads((API / "official_api_registry.json").read_text(encoding="utf-8"))

    def test_registry_counts_and_unique_provider_ids(self):
        ids = [item["provider_id"] for item in self.core["provider_records"]]
        api_ids = [item["provider_id"] for item in self.api["providers"]]
        self.assertEqual(self.core["provider_count"], len(ids))
        self.assertEqual(len(set(ids)), len(ids))
        self.assertCountEqual(ids, api_ids)
        self.assertEqual(self.api["provider_reference_count"], len(api_ids))
        self.assertEqual(self.api["api_scope_policy"]["live_integrations_verified"], 0)

    def check_package(self, directory, modules):
        for name in ("provider.json", "README.md", "manager.py", "manager.php"):
            self.assertTrue((directory / name).is_file(), directory / name)
        for module in modules:
            for name in ("module.json", "manager.py", "manager.php"):
                path = directory / "modules" / module / name
                self.assertTrue(path.is_file(), path)

    def test_every_core_provider_has_standard_package(self):
        modules = ("authentication", "capabilities", "docs", "events", "lifecycle",
                   "models", "schemas", "security", "services", "tests")
        for record in self.core["provider_records"]:
            with self.subTest(provider=record["provider_id"]):
                self.check_package(CORE / f"{record['provider_id']}_database_core_ecosystem", modules)

    def test_every_api_provider_has_standard_package_and_no_live_integration(self):
        modules = ("providers", "authentication", "clients", "endpoints",
                   "adapters", "schemas", "rate_limits", "webhooks")
        for record in self.api["providers"]:
            with self.subTest(provider=record["provider_id"]):
                self.check_package(API / f"{record['provider_id']}_database_api_ecosystem", modules)
                self.assertEqual(record["integration_status"], "NOT_CONFIGURED")
                self.assertIs(record["live_connection_verified"], False)


if __name__ == "__main__":
    unittest.main()
