"""Tests for the canonical Google integration ecosystem."""
import os
import unittest
from unittest.mock import patch
from .models import GoogleIntegrationConfig
from .service import GoogleIntegrationEcosystem


class GoogleIntegrationEcosystemTests(unittest.TestCase):
    def test_metadata(self):
        self.assertIn("GOOGLE_DRIVE", GoogleIntegrationEcosystem().metadata()["capabilities"])

    def test_rejects_http_redirect_uri(self):
        with self.assertRaises(ValueError):
            GoogleIntegrationConfig(redirect_uri="http://example.test/callback").validate()

    def test_readiness_does_not_claim_live_connection(self):
        values = {
            "GOOGLE_CLIENT_ID": "client",
            "GOOGLE_CLIENT_SECRET": "S3CR3T_VALUE_123",
            "GOOGLE_REDIRECT_URI": "https://example.test/callback",
        }
        with patch.dict(os.environ, values, clear=False):
            result = GoogleIntegrationEcosystem().readiness()
        self.assertEqual(result["status"], "CONFIGURED_NOT_VERIFIED")
        self.assertFalse(result["live_connection_verified"])
        self.assertFalse(result["secret_values_exposed"])
        self.assertNotIn(values["GOOGLE_CLIENT_SECRET"], repr(result))
        self.assertNotIn(values["GOOGLE_CLIENT_ID"], repr(result))


if __name__ == "__main__":
    unittest.main()
