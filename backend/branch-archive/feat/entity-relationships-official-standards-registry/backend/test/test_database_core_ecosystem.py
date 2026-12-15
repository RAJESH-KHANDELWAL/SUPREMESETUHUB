"""Contract tests for the metadata-only Global Database Core."""
import unittest

from backend.core.global_ecosystem.global_core_ecosystem.global_database_core_ecosystem.manager import (
    get_provider,
    list_providers,
    validate_catalog,
)
from backend.core.global_ecosystem.global_core_ecosystem.global_database_core_ecosystem.orchestrator import (
    resolve_provider,
)


class DatabaseCoreContractTests(unittest.TestCase):
    def test_catalog_has_unique_curated_api_mirrored_providers(self):
        providers = list_providers()
        self.assertEqual(len(providers), 76)
        self.assertEqual(len({provider["provider_id"] for provider in providers}), 76)
        self.assertTrue(all(p["implementation_status"] == "METADATA_ONLY" for p in providers))
        self.assertTrue(all(p["live_connection_verified"] is False for p in providers))

    def test_canonical_provider_packages_have_manifests(self):
        result = validate_catalog()
        self.assertTrue(result["valid"])
        self.assertEqual(result["missing_provider_packages"], [])

    def test_unknown_and_invalid_provider_ids_are_not_resolved(self):
        self.assertIsNone(get_provider("not-a-provider"))
        self.assertIsNone(get_provider(None))
        self.assertIsNone(get_provider(" "))
        self.assertFalse(resolve_provider("not-a-provider")["ready"])

    def test_known_provider_is_catalog_only_not_runtime_ready(self):
        for provider_id in ("postgresql", "aws"):
            result = resolve_provider(provider_id)
            self.assertFalse(result["ready"])
            self.assertEqual(result["reason"], "catalog_only_no_runtime_adapter")
            self.assertFalse(result["live_connection_verified"])


if __name__ == "__main__":
    unittest.main()
