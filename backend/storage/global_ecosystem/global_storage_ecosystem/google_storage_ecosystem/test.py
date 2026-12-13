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
            self.assertEqual(result["provider"], "Google")
            self.assertEqual(result["layer"], "STORAGE")
            self.assertEqual(result["ecosystem"], "GOOGLE STORAGE ECOSYSTEM")
            self.assertEqual(result["root_path"], GoogleStorageEcosystemManager.ROOT_PATH)
            self.assertEqual(result["adapter"], "LocalJSONStore")
            self.assertFalse(result["provider_cloud_connection_verified"])
            self.assertEqual(
                result["official_catalog_snapshots"],
                "AVAILABLE_LOCAL_METADATA_STORAGE",
            )


if __name__ == "__main__":
    unittest.main()


def test_manager_object_store_round_trip_and_delete():
    with tempfile.TemporaryDirectory() as directory:
        manager = GoogleStorageEcosystemManager(directory)
        manager.put_object("profile-photo", b"image-content")
        assert manager.get_object("profile-photo") == b"image-content"
        assert manager.list_object_keys() == ["profile-photo"]
        assert manager.delete_object("profile-photo") is True
        assert manager.get_object("profile-photo") is None
