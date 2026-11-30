"""Tests for the Apple-wide official offerings catalogue."""
from __future__ import annotations

import unittest
from pathlib import Path

from backend.core.global_ecosystem.global_core_ecosystem.apple_core_ecosystem.manager import get_manager


class AppleOfficialOfferingsInventoryTests(unittest.TestCase):
    def setUp(self):
        self.manager = get_manager()
        self.inventory = self.manager.provider_work_map()

    def test_declared_counts_match_catalogue(self):
        self.assertEqual(self.inventory["category_count"], 15)
        self.assertEqual(self.inventory["offering_count"], 187)
        self.assertEqual(sum(x["offering_count"] for x in self.inventory["categories"]), 187)

    def test_category_and_offering_ids_are_unique(self):
        categories = self.manager.list_official_categories()
        offerings = self.manager.list_official_offerings()
        category_ids = [x["id"] for x in categories]
        offering_ids = [x["id"] for x in offerings]
        self.assertEqual(len(category_ids), len(set(category_ids)))
        self.assertEqual(len(offering_ids), len(set(offering_ids)))

    def test_every_offering_has_source_and_layer_mapping(self):
        for offering in self.manager.list_official_offerings():
            self.assertTrue(offering["official_source_url"], offering["id"])
            self.assertEqual(offering["core_mapping"], "apple_core_ecosystem")
            self.assertTrue(offering["api_relationship"], offering["id"])
            self.assertTrue(offering["regional_availability"], offering["id"])
            self.assertTrue(offering["core_module"].endswith(offering["folder"]))

    def test_category_filter_and_lookup(self):
        hardware = self.manager.list_official_offerings("hardware_products")
        self.assertTrue(hardware)
        self.assertIsNotNone(self.manager.get_official_offering("iphone"))
        self.assertIsNotNone(self.manager.get_official_offering("apple_business"))
        self.assertIsNone(self.manager.get_official_offering("not-an-offering"))
        self.assertEqual(self.manager.list_official_offerings("not-a-category"), [])

    def test_every_offering_has_direct_python_and_php_family_managers(self):
        family_root = Path(__file__).resolve().parents[1]
        for offering in self.manager.list_official_offerings():
            folder = family_root / offering["folder"]
            self.assertTrue((folder / "manager.py").is_file(), offering["id"])
            self.assertTrue((folder / "manager.php").is_file(), offering["id"])

    def test_status_is_catalog_only(self):
        self.assertFalse(self.inventory["live_connection_verified"])
        self.assertEqual(self.inventory["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
