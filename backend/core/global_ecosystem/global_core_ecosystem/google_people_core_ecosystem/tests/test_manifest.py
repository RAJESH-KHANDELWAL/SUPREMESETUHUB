"""Manifest and capability tests for Google People Core."""
import unittest

from ..ecosystem_config import (
    API_NAME, AVAILABILITY, LIVE_CONNECTION_ENABLED, PRODUCT_ID, PRODUCT_NAME,
)
from ..schemas.product_schema import validate


class GooglePeopleCoreContractTests(unittest.TestCase):
    def test_canonical_product_mapping(self):
        self.assertEqual(PRODUCT_ID, "contacts")
        self.assertEqual(PRODUCT_NAME, "Google Contacts")
        self.assertEqual(API_NAME, "People API")
        self.assertEqual(AVAILABILITY, "API_AVAILABLE")

    def test_live_connection_is_not_claimed(self):
        self.assertFalse(LIVE_CONNECTION_ENABLED)

    def test_manifest_schema_accepts_canonical_metadata(self):
        self.assertTrue(validate({
            "provider": "google",
            "product_id": PRODUCT_ID,
            "product_name": PRODUCT_NAME,
            "category": "CONTACTS",
            "availability": AVAILABILITY,
        }))


if __name__ == "__main__":
    unittest.main()
