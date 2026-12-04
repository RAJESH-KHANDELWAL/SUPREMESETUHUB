"""Root-level offline contract tests for the Google Cloud catalogue."""
import unittest

from .manager import GoogleCloudEcosystemManager


class GoogleCloudEcosystemSmokeTest(unittest.TestCase):
    def test_status_is_catalogue_only(self):
        status = GoogleCloudEcosystemManager().status()
        self.assertEqual(status["layer"], "CLOUD")
        self.assertEqual(status["ecosystem"], "GOOGLE CLOUD ECOSYSTEM")
        self.assertFalse(status["live_connection_verified"])
        self.assertFalse(status["provisioning_enabled"])

    def test_catalogue_diagnostics_are_complete(self):
        diagnostics = GoogleCloudEcosystemManager().diagnostics()
        self.assertEqual(diagnostics["status"], "ok", diagnostics)


if __name__ == "__main__":
    unittest.main()
