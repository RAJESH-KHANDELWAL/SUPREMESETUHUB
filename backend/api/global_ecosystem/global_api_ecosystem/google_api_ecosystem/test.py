"""Root-level smoke tests for the Google API manager contract."""
import unittest

from .manager import GoogleAPIEcosystemManager


class GoogleApiManagerSmokeTest(unittest.TestCase):
    def test_status_does_not_claim_live_connectivity(self):
        result = GoogleAPIEcosystemManager().status()
        self.assertEqual(result["provider"], "Google")
        self.assertFalse(result["live_connection_verified"])

    def test_product_catalog_is_listed(self):
        result = GoogleAPIEcosystemManager().list_products()
        self.assertTrue(result["success"])
        self.assertGreaterEqual(result["count"], 0)


if __name__ == "__main__":
    unittest.main()
