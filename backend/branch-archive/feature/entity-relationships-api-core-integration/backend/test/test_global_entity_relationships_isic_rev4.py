from __future__ import annotations

import unittest

from backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.reference_classifications.isic_rev4 import manager as core
from backend.api.global_ecosystem.global_api_ecosystem.global_entity_relationships_api_ecosystem.reference_classifications.isic_rev4 import manager as api


class ISICRev4ReferenceTests(unittest.TestCase):
    def test_all_21_official_broad_sections_are_present(self):
        sections = core.list_sections()
        self.assertEqual(len(sections), 21)
        self.assertEqual([item["code"] for item in sections], list("ABCDEFGHIJKLMNOPQRSTU"))
        self.assertEqual(len({item["code"] for item in sections}), 21)

    def test_lookup_is_case_insensitive_and_returns_copy(self):
        item = core.get_section("a")
        self.assertEqual(item["name"], "Agriculture, forestry and fishing")
        item["name"] = "mutated"
        self.assertNotEqual(core.get_section("A")["name"], "mutated")
        self.assertIsNone(core.get_section("ZZ"))

    def test_api_delegates_to_core_canonical_data(self):
        self.assertEqual(api.list_sections(), core.list_sections())
        self.assertEqual(api.get_section("U"), core.get_section("U"))
        self.assertEqual(api.status()["canonical_owner"], "CORE")

    def test_scope_is_not_misrepresented_as_universal_entity_taxonomy(self):
        summary = core.source_summary()
        self.assertEqual(summary["broad_section_count"], 21)
        self.assertFalse(summary["is_universal_entity_taxonomy"])
        self.assertFalse(core.status()["complete_detailed_hierarchy"])


if __name__ == "__main__":
    unittest.main()
