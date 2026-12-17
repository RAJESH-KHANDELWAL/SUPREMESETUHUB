import unittest
from manager import status

class CanonicalDatabaseManagerTest(unittest.TestCase):
    def test_manager_contract(self):
        result = status()
        self.assertEqual(result["provider"], "Google")
        self.assertEqual(result["layer"], "DATABASE")
        self.assertGreater(result["product_namespace_directory_count"], 0)
        self.assertTrue(result["manager_pair_present"])
        self.assertFalse(result["live_connection_verified"])

if __name__ == "__main__":
    unittest.main()
