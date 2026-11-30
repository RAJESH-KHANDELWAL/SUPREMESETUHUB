"""Tests for the Apple-wide official offerings catalogue."""
from __future__ import annotations

import unittest

from backend.core.global_ecosystem.global_core_ecosystem.apple_core_ecosystem.apple_official_offerings_core_ecosystem.manager import get_manager


class AppleOfficialOfferingsInventoryTests(unittest.TestCase):
    def setUp(self):
        self.manager = get_manager()
        self.inventory = self.manager.list_inventory()

    def test_declared_counts_match_catalogue(self):
        self.assertEqual(self.inventory["category_count"], len(self.inventory["categories"]))
        self.assertEqual(self.inventory["offering_count"], len(self.manager.list_offerings()))
        self.assertEqual(self.inventory["category_count"], 15)
        self.assertEqual(self.inventory["offering_count"], 187)

    def test_category_and_offering_ids_are_unique(self):
        category_ids = [category["id"] for category in self.manager.list_categories()]
        offering_ids = [item["id"] for item in self.manager.list_offerings()]
        self.assertEqual(len(category_ids), len(set(category_ids)))
        self.assertEqual(len(offering_ids), len(set(offering_ids)))

    def test_every_offering_has_source_and_layer_mapping(self):
        for offering in self.manager.list_offerings():
            self.assertTrue(offering["official_source_url"], offering["id"])
            self.assertEqual(offering["core_mapping"], "apple_core_ecosystem")
            self.assertTrue(offering["api_relationship"], offering["id"])
            self.assertTrue(offering["regional_availability"], offering["id"])

    def test_category_filter_and_lookup(self):
        hardware = self.manager.list_offerings("hardware_products")
        self.assertTrue(hardware)
        self.assertIsNotNone(self.manager.get_category("hardware_products"))
        self.assertIsNotNone(self.manager.get_offering("iphone"))
        self.assertIsNone(self.manager.get_category("not-a-category"))
        self.assertIsNone(self.manager.get_offering("not-an-offering"))

    def test_every_offering_has_python_and_php_family_managers(self):
        from pathlib import Path

        family_root = (
            Path(__file__).resolve().parents[1]
            / "apple_official_offerings_core_ecosystem"
        )
        for offering in self.manager.list_offerings():
            slug = offering["id"].removeprefix("apple_")
            folder = family_root / f"apple_{slug}_core_ecosystem"
            self.assertTrue((folder / "manager.py").is_file(), offering["id"])
            self.assertTrue((folder / "manager.php").is_file(), offering["id"])

    def test_status_is_catalog_only_and_count_consistent(self):
        status = self.manager.status()
        self.assertTrue(status["success"])
        self.assertTrue(status["inventory_count_matches"])
        self.assertFalse(status["live_connection_verified"])
        self.assertEqual(status["api_calls_performed"], 0)


if __name__ == "__main__":
    unittest.main()
