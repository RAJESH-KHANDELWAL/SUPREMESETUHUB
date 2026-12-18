"""Offline tests for an individual Google Cloud product record."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class GoogleCloudProductRecordTest(unittest.TestCase):
    def test_product_record_is_source_scoped(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data.get("product", {}).get("name"))
        self.assertTrue(data.get("evidence", {}).get("source_url"))
        self.assertEqual(data.get("implementation_status"), "CATALOG_ONLY")
        self.assertEqual(data.get("technical_mapping_status"), "NOT_YET_MAPPED")
    def test_local_manager_files_exist(self):
        self.assertTrue((ROOT / "manager.py").is_file())
        self.assertTrue((ROOT / "manager.php").is_file())

if __name__ == "__main__":
    unittest.main()
