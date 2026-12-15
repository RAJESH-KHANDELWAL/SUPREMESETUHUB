"""Offline structural tests for the Google SERVER ecosystem."""
import unittest
try:
    from .structure_audit import audit_structure
except ImportError:
    from structure_audit import audit_structure


class GoogleServerStructureTests(unittest.TestCase):
    def test_all_product_namespaces_have_required_files(self):
        result = audit_structure()
        self.assertEqual(result["layer"], "SERVER")
        self.assertEqual(result["folder_count"], 66)
        self.assertEqual(result["status"], "ok", result["missing"])


if __name__ == "__main__":
    unittest.main()
