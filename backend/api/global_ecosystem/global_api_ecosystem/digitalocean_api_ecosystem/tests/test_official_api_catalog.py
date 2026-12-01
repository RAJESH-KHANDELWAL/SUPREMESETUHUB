"""Tests for the DigitalOcean official API inventory."""
import unittest
from ..official_api_assessment_catalog import get_api_catalog
from ..manager import get_manager

class DigitalOceanOfficialAPICatalogTests(unittest.TestCase):
    def test_five_official_api_surfaces_are_registered(self):
        catalog = get_api_catalog()
        self.assertEqual(catalog["api_surface_count"], 5)
        self.assertEqual({item["id"] for item in catalog["api_surfaces"]},
            {"digitalocean-control-plane", "spaces", "oauth", "metadata", "documentation-search"})

    def test_public_endpoint_inventory_matches_reference_snapshot(self):
        catalog = get_api_catalog()
        self.assertEqual(catalog["public_endpoint_group_count"], 61)
        self.assertEqual(catalog["public_endpoint_count"], 932)
        self.assertEqual(catalog["inference_group_count"], 4)
        self.assertEqual(catalog["inference_endpoint_count"], 21)

    def test_manager_is_metadata_only(self):
        status = get_manager().status()
        self.assertFalse(status["live_api_calls_enabled"])
        self.assertEqual(status["api_calls_performed"], 0)

if __name__ == "__main__":
    unittest.main()
