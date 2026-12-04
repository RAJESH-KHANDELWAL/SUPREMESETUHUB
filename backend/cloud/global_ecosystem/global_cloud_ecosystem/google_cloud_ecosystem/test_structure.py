"""Offline structural contract tests for Google Cloud catalogue packages."""
import unittest
try:
    from .structure_audit import audit_structure
except ImportError:
    from structure_audit import audit_structure

class GoogleCloudStructureTests(unittest.TestCase):
    def test_all_categories_and_product_records_have_required_files(self):
        result = audit_structure()
        self.assertEqual(result["layer"], "CLOUD")
        self.assertEqual(result["category_count"], 14)
        self.assertEqual(result["product_record_count"], 188)
        self.assertEqual(result["status"], "ok", result["missing"])

if __name__ == "__main__":
    unittest.main()
