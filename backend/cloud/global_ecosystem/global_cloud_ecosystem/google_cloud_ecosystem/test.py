"""Root-level offline tests for the Google Cloud catalogue and package structure."""
import unittest
from .manager import GoogleCloudEcosystemManager
from .structure_audit import audit_structure

class GoogleCloudEcosystemSmokeTest(unittest.TestCase):
    def test_status_is_catalogue_only(self):
        status = GoogleCloudEcosystemManager().status()
        self.assertEqual(status["layer"], "CLOUD")
        self.assertEqual(status["ecosystem"], "GOOGLE CLOUD ECOSYSTEM")
        self.assertFalse(status["live_connection_verified"])
        self.assertFalse(status["provisioning_enabled"])
    def test_catalogue_diagnostics_are_complete(self):
        diagnostics = GoogleCloudEcosystemManager().diagnostics()
        self.assertEqual(diagnostics["status"], "ok", diagnostics)
    def test_all_category_and_product_folders_have_required_files(self):
        audit = audit_structure()
        self.assertEqual(audit["category_count"], 14)
        self.assertEqual(audit["product_record_count"], 188)
        self.assertEqual(audit["status"], "ok", audit["missing"])

if __name__ == "__main__":
    unittest.main()
