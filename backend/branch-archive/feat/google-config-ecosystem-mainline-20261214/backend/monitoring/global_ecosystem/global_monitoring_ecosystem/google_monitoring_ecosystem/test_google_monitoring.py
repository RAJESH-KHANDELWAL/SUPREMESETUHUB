"""Offline tests for Google monitoring metadata and readiness."""
import os
import unittest
from unittest.mock import patch
from .service import GoogleMonitoringEcosystem


class GoogleMonitoringEcosystemTests(unittest.TestCase):
    def test_capabilities(self):
        self.assertIn("CLOUD_LOGGING", GoogleMonitoringEcosystem().metadata()["capabilities"])

    def test_default_is_not_configured(self):
        with patch.dict(os.environ, {"GOOGLE_CLOUD_PROJECT": "", "GOOGLE_APPLICATION_CREDENTIALS": ""}, clear=False):
            result = GoogleMonitoringEcosystem().readiness()
        self.assertEqual(result["status"], "NEEDS_CONFIGURATION")
        self.assertFalse(result["live_connection_verified"])
        self.assertFalse(result["telemetry_collection_enabled"])


if __name__ == "__main__":
    unittest.main()
