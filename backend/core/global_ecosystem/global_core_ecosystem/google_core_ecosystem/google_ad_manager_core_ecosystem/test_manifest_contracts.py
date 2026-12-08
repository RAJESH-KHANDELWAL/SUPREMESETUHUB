import unittest

from .ecosystem_config import LIVE_CONNECTION_ENABLED, PRODUCT_ID, PRODUCT_NAME


class GoogleAdManagerContractTests(unittest.TestCase):
    def test_product_identity(self):
        self.assertEqual(PRODUCT_ID, "google_ad_manager")
        self.assertTrue(PRODUCT_NAME)

    def test_live_connection_is_not_claimed(self):
        self.assertFalse(LIVE_CONNECTION_ENABLED)


if __name__ == "__main__":
    unittest.main()
