"""Root-level tests for the Google Storage manager and local JSON adapter."""
import tempfile
import unittest

from .manager import GoogleStorageEcosystemManager


class GoogleStorageManagerTest(unittest.TestCase):
    def test_round_trip_and_delete(self):
        with tempfile.TemporaryDirectory() as directory:
            manager = GoogleStorageEcosystemManager(directory)
            manager.put("catalog", "google-products", {"provider": "Google"})
            self.assertEqual(manager.get("catalog", "google-products"), {"provider": "Google"})
            self.assertTrue(manager.delete("catalog", "google-products"))
            self.assertIsNone(manager.get("catalog", "google-products"))

    def test_status_does_not_claim_google_cloud_connection(self):
        with tempfile.TemporaryDirectory() as directory:
            result = GoogleStorageEcosystemManager(directory).status()
            self.assertFalse(result["provider_cloud_connection_verified"])


if __name__ == "__main__":
    unittest.main()
