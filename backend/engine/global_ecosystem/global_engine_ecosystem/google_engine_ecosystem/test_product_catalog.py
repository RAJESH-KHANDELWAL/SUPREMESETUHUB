"""Offline structural tests for the Google ENGINE product index."""
import unittest
try:
    from .product_catalog import load_index, list_products
except ImportError:
    from product_catalog import load_index, list_products
class ProductCatalogTests(unittest.TestCase):
    def test_layer_and_products(self):
        self.assertEqual(load_index()["layer"], "ENGINE")
        self.assertGreater(len(list_products()), 0)
    def test_unique_product_ids(self):
        ids = [row["product_id"] for row in list_products()]
        self.assertEqual(len(ids), len(set(ids)))
if __name__ == "__main__":
    unittest.main()
