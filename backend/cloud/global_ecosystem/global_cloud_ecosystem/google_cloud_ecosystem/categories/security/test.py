"""Offline validation for a Google Cloud product category."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class GoogleCloudCategoryTest(unittest.TestCase):
    def test_category_catalog_is_consistent(self):
        data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        self.assertTrue(data.get("category_id"))
        self.assertTrue(data.get("category_name"))
        self.assertTrue(data.get("source_url"))
        self.assertEqual(data.get("product_count"), len(data.get("products", [])))
    def test_read_only_manager_files_exist(self):
        self.assertTrue((ROOT / "manager.py").is_file())
        self.assertTrue((ROOT / "manager.php").is_file())

if __name__ == "__main__":
    unittest.main()
