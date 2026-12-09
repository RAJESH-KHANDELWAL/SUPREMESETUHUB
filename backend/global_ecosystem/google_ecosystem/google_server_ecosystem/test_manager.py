"""Offline contract test for the Google SERVER provider index."""
import unittest
from backend.global_ecosystem.google_ecosystem.google_server_ecosystem.manager import status

class ManagerContractTest(unittest.TestCase):
    def test_status(self):
        result = status()
        self.assertEqual(result["ecosystem"], "Google")
        self.assertEqual(result["layer"], "SERVER")
        self.assertEqual(result["status"], "metadata_index_ready")
        self.assertTrue(all(result["required_files"].values()))
        self.assertFalse(result["live_google_connection_verified"])

if __name__ == "__main__":
    unittest.main()
