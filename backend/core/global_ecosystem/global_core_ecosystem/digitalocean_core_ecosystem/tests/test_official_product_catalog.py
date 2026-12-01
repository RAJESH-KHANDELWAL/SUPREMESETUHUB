"""Tests for the official DigitalOcean product directory."""
import unittest
from .product_catalog import get_product_catalog, get_product, list_products
from .manager import get_manager

class DigitalOceanOfficialProductCatalogTests(unittest.TestCase):
    def test_product_catalog_is_populated(self):
        catalog = get_product_catalog()
        self.assertEqual(catalog["provider"], "digitalocean")
        self.assertEqual(catalog["product_count"], 49)
        self.assertGreaterEqual(len(catalog["products"]), 49)

    def test_product_lookup_and_category_filter(self):
        self.assertEqual(get_product("droplets")["name"], "Droplets")
        self.assertTrue(all(p["category"] == "compute" for p in list_products("compute")))

    def test_manager_exposes_official_products(self):
        status = get_manager().status()
        self.assertEqual(status["product_count"], 49)
        self.assertFalse(status["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
