"""Root-level offline tests for the Google ENGINE manager and package structure."""
import unittest
from .manager import EcosystemEngineManager
from .structure_audit import audit_structure

class GoogleEngineManagerSmokeTest(unittest.TestCase):
    def test_engine_status_identifies_layer(self):
        result = EcosystemEngineManager().status()
        self.assertEqual(result["layer"], "ENGINE")
        self.assertEqual(result["ecosystem"], "GOOGLE ENGINE ECOSYSTEM")
        self.assertFalse(result["live_connection_verified"])
        self.assertEqual(result["remote_workloads_executed"], 0)
    def test_all_product_folders_have_required_files(self):
        audit = audit_structure()
        self.assertEqual(audit["folder_count"], 64)
        self.assertEqual(audit["status"], "ok", audit["missing"])

if __name__ == "__main__":
    unittest.main()
