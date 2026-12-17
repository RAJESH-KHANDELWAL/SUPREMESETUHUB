import unittest

from backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.official_global_inventory import manager as core
from backend.api.global_ecosystem.global_api_ecosystem.global_entity_relationships_api_ecosystem.official_global_inventory import manager as api


class OfficialGlobalInventoryTests(unittest.TestCase):
    def test_initial_source_register_is_present(self):
        sources = core.list_sources()
        self.assertEqual(len(sources), 11)
        self.assertEqual(len({item["id"] for item in sources}), 11)

    def test_source_lookup_is_case_insensitive(self):
        self.assertEqual(core.get_source("gleif-lei")["authority"], "Global Legal Entity Identifier Foundation")
        self.assertIsNone(core.get_source("NOT-A-REAL-SOURCE"))

    def test_domain_filter(self):
        self.assertEqual(len(core.list_sources("geography")), 2)
        self.assertEqual(core.list_sources("not-a-domain"), [])

    def test_api_delegates_to_core(self):
        self.assertEqual(api.list_sources(), core.list_sources())
        self.assertEqual(api.get_source("W3C-RDF"), core.get_source("W3C-RDF"))
        self.assertEqual(api.status()["canonical_owner"], "CORE")

    def test_no_false_exhaustiveness_claim(self):
        self.assertFalse(core.status()["global_exhaustiveness_claimed"])
        self.assertFalse(core.status()["source_records_imported"])


if __name__ == "__main__":
    unittest.main()
