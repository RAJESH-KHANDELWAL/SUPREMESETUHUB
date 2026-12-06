import unittest

from .capabilities_catalog import CAPABILITIES
from .ecosystem_config import PRODUCT_ID, PRODUCT_NAME, LIVE_CONNECTION_ENABLED
from .lifecycle_state import transition
from .schemas_product_schema import validate
from .security_policy import evaluate
from .services_core_service import ProductCoreService


class GoogleWorkspaceAdminContractTests(unittest.TestCase):
    def test_identity_and_non_live_status(self):
        self.assertEqual(PRODUCT_ID, "google_workspace_admin")
        self.assertTrue(PRODUCT_NAME)
        self.assertFalse(LIVE_CONNECTION_ENABLED)
        self.assertFalse(CAPABILITIES["live"])

    def test_manifest_and_readiness_are_metadata_only(self):
        service = ProductCoreService()
        self.assertTrue(validate(service.describe()))
        self.assertFalse(service.readiness()["live_connection"])

    def test_connection_requires_external_verification(self):
        self.assertTrue(transition("ADAPTER_PENDING", "CONNECTED")["requires_external_verification"])

    def test_destructive_capability_requires_authorization_and_consent(self):
        self.assertFalse(evaluate("write", authorized=True, consent=False)["allowed"])
        self.assertTrue(evaluate("write", authorized=True, consent=True)["allowed"])


if __name__ == "__main__":
    unittest.main()
