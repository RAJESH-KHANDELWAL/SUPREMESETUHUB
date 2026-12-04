"""Root-level offline contract tests for the Google SERVER ecosystem."""
import unittest

from .manager import GoogleServerEcosystemManager


class GoogleServerEcosystemSmokeTest(unittest.TestCase):
    def test_status_identifies_server_layer(self):
        status = GoogleServerEcosystemManager().status()
        self.assertEqual(status["layer"], "SERVER")
        self.assertEqual(status["ecosystem"], "GOOGLE SERVER ECOSYSTEM")
        self.assertFalse(status["live_connection_verified"])

    def test_server_namespaces_are_discovered(self):
        inventory = GoogleServerEcosystemManager().list_families()
        self.assertGreater(inventory["count"], 0)
        self.assertEqual(inventory["count"], inventory["expected_count"])


if __name__ == "__main__":
    unittest.main()
