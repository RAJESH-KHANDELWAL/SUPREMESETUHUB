"""Offline contract tests for the Google SERVER provider namespace."""
import unittest

from .manager import GoogleServerManager


class GoogleServerManagerTests(unittest.TestCase):
    def test_server_status_is_metadata_only(self):
        result = GoogleServerManager().status()
        self.assertEqual(result["layer"], "SERVER")
        self.assertEqual(result["provider_id"], "google")
        self.assertFalse(result["provisioning_enabled"])
        self.assertFalse(result["live_server_connection_verified"])


if __name__ == "__main__":
    unittest.main()
