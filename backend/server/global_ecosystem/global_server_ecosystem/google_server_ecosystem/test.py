"""Root-level offline tests for the Google SERVER manager and package structure."""
import unittest
from .manager import GoogleServerEcosystemManager
from .structure_audit import audit_structure

class GoogleServerEcosystemSmokeTest(unittest.TestCase):
    def test_status_identifies_server_layer(self):
        status = GoogleServerEcosystemManager().status()
        self.assertEqual(status["layer"], "SERVER")
        self.assertEqual(status["ecosystem"], "GOOGLE SERVER ECOSYSTEM")
        self.assertFalse(status["live_connection_verified"])
    def test_server_namespaces_are_discovered(self):
        inventory = GoogleServerEcosystemManager().list_families()
        self.assertEqual(inventory["count"], 66)
        self.assertEqual(inventory["count"], inventory["expected_count"])
    def test_all_product_folders_have_required_files(self):
        audit = audit_structure()
        self.assertEqual(audit["folder_count"], 66)
        self.assertEqual(audit["status"], "ok", audit["missing"])

if __name__ == "__main__":
    unittest.main()
