"""Offline tests for the Google integration readiness adapter."""
import os
import unittest
from unittest.mock import patch

from .google import GoogleProvider


class GoogleProviderTests(unittest.TestCase):
    def test_metadata_lists_google_capabilities(self):
        metadata = GoogleProvider().metadata()
        self.assertEqual(metadata["name"], "GOOGLE")
        self.assertIn("GOOGLE_CLOUD_DNS", metadata["capabilities"])

    def test_unconfigured_is_not_verified(self):
        keys = {
            "GOOGLE_CLIENT_ID": "",
            "GOOGLE_CLIENT_SECRET": "",
            "GOOGLE_REDIRECT_URI": "",
            "GOOGLE_CLOUD_PROJECT": "",
            "GOOGLE_APPLICATION_CREDENTIALS": "",
        }
        with patch.dict(os.environ, keys, clear=False):
            result = GoogleProvider().health()
        self.assertEqual(result["status"], "NEEDS_CONFIGURATION")
        self.assertFalse(result["live_connection_verified"])

    def test_oauth_configuration_is_reported_without_secret_values(self):
        values = {
            "GOOGLE_CLIENT_ID": "client-id",
            "GOOGLE_CLIENT_SECRET": "do-not-return-this",
            "GOOGLE_REDIRECT_URI": "https://example.test/oauth/callback",
        }
        with patch.dict(os.environ, values, clear=False):
            result = GoogleProvider().health()
        self.assertEqual(result["status"], "CONFIGURED_NOT_VERIFIED")
        self.assertNotIn("do-not-return-this", repr(result))
        self.assertFalse(result["live_connection_verified"])


if __name__ == "__main__":
    unittest.main()
