"""Unit tests for flat Google Google Photos Core metadata contracts."""
import unittest

from .contracts import (
    capabilities, evaluate_capability, make_event, product_descriptor,
    transition, validate_product_metadata,
)
from .ecosystem_config import PRODUCT_ID, PRODUCT_NAME, LIVE_CONNECTION_ENABLED


class FlatContractTests(unittest.TestCase):
    def test_product_identity(self):
        descriptor = product_descriptor()
        self.assertEqual(descriptor.product_id, PRODUCT_ID)
        self.assertEqual(descriptor.name, PRODUCT_NAME)

    def test_capabilities_are_metadata_only(self):
        self.assertFalse(capabilities()["live"])
        self.assertFalse(LIVE_CONNECTION_ENABLED)

    def test_event_identity(self):
        event = make_event("catalog.updated", "tenant-1")
        self.assertEqual(event["product_id"], PRODUCT_ID)

    def test_lifecycle_requires_external_verification_for_connected(self):
        self.assertTrue(transition("ADAPTER_PENDING", "CONNECTED")["requires_external_verification"])

    def test_metadata_validation(self):
        self.assertTrue(validate_product_metadata({
            "provider": "google", "product_id": PRODUCT_ID,
            "product_name": PRODUCT_NAME, "category": "MEDIA",
            "availability": "LIMITED_API_AND_SCOPE_AVAILABILITY",
        }))

    def test_write_requires_authorization_and_consent(self):
        self.assertFalse(evaluate_capability("write", authorized=False)["allowed"])
        self.assertFalse(evaluate_capability("write", authorized=True)["allowed"])
        self.assertTrue(evaluate_capability("write", authorized=True, consent=True)["allowed"])


if __name__ == "__main__":
    unittest.main()
