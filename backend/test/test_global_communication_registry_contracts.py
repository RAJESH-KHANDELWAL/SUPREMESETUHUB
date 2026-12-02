"""Offline structural contracts for communication CORE/API registries."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core/global_ecosystem/global_core_ecosystem/global_communication_core_ecosystem"
API = ROOT / "api/global_ecosystem/global_api_ecosystem/global_communication_api_ecosystem"

class CommunicationRegistryContracts(unittest.TestCase):
    def test_core_provider_and_domain_counts(self):
        providers = json.loads((CORE / "provider_directory_registry.json").read_text())
        domains = json.loads((CORE / "communication_domain_registry.json").read_text())
        self.assertEqual(providers["provider_count"], len(providers["providers"]))
        self.assertEqual(domains["domain_count"], len(domains["domains"]))
        self.assertEqual(providers["provider_count"], 95)
        self.assertEqual(domains["domain_count"], 28)

    def test_api_registry_aligns_to_core_without_claiming_connections(self):
        core = json.loads((CORE / "provider_directory_registry.json").read_text())
        api = json.loads((API / "official_api_registry.json").read_text())
        self.assertEqual({p["id"] for p in core["providers"]}, {p["provider_id"] for p in api["providers"]})
        self.assertEqual(api["provider_reference_count"], len(api["providers"]))
        self.assertEqual(api["api_coverage_policy"]["live_integrations_verified"], 0)
        self.assertTrue(all(p["integration_status"] == "NOT_CONFIGURED" for p in api["providers"]))

if __name__ == "__main__": unittest.main()
