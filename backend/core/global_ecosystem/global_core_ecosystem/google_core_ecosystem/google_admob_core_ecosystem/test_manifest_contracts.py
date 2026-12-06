"""Tests for AdMob product identity, manifest and metadata-only boundaries."""
import unittest

from . import _manifest
from .ecosystem_config import PRODUCT_ID, PRODUCT_NAME, LIVE_CONNECTION_ENABLED
from .schemas_product_schema import validate
from .services_core_service import ProductCoreService


class GoogleAdMobManifestContracts(unittest.TestCase):
    def test_product_identity(self):
        self.assertEqual(PRODUCT_ID, "google_admob")
        self.assertEqual(PRODUCT_NAME, "Google AdMob")

    def test_manifest_is_valid(self):
        manifest = _manifest()
        self.assertTrue(validate(manifest))
        self.assertEqual(manifest["product_id"], PRODUCT_ID)

    def test_live_connection_is_not_claimed(self):
        self.assertFalse(LIVE_CONNECTION_ENABLED)
        self.assertFalse(_manifest()["live_connection"])
        self.assertFalse(ProductCoreService().readiness()["live_connection"])

    def test_readiness_is_metadata_only(self):
        self.assertEqual(ProductCoreService().readiness()["status"], "ADAPTER_NOT_VERIFIED")


if __name__ == "__main__":
    unittest.main()
