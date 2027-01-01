"""Focused tests for the Google DATABASE official catalog contract."""
import unittest

from .manager import GoogleOfficialCatalogDatabaseManager


class GoogleOfficialCatalogDatabaseManagerTests(unittest.TestCase):
    def test_normalizes_source_attributed_records_and_deduplicates(self):
        rows = GoogleOfficialCatalogDatabaseManager.normalize_records(
            [
                {"product_name": "Drive", "source_url": "https://about.google/products/"},
                {"product_name": "Fake", "source_url": "http://example.com"},
                {"product_name": "Spoofed", "source_url": "https://attacker.example/catalog"},
                {"product_name": "Drive", "source_url": "https://about.google/products/"},
            ],
            record_type="product",
        )
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["provider"], "GOOGLE")
        self.assertEqual(rows[0]["verification_status"], "SOURCE_ATTRIBUTED_NOT_LIVE_VERIFIED")

    def test_invalid_urls_do_not_block_valid_discovery_rows(self):
        rows = GoogleOfficialCatalogDatabaseManager.normalize_records(
            [{"api_id": "drive", "source_url": url} for url in (
                "https://[invalid", "https://about.google:wrong/",
                "https://@about.google/", "https://about.google:8080/",
                "https://discovery.googleapis.com/discovery/v1/apis",
            )], record_type="api",
        )
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["source_url"], "https://discovery.googleapis.com/discovery/v1/apis")

    def test_modified_snapshots_never_reach_repository(self):
        from unittest.mock import Mock
        repository = Mock()
        manager = GoogleOfficialCatalogDatabaseManager(repository)
        snapshot = manager.prepare_snapshot("example", [], [])
        for change in ({"counts": {}}, {"products": [{}]}, {"apis": None},
                       {"live_google_connection_verified": True}):
            with self.assertRaisesRegex(ValueError, "INVALID_GOOGLE_CATALOG_SNAPSHOT"):
                manager.save_snapshot({**snapshot, **change})
        repository.save_snapshot.assert_not_called()

    def test_rejects_unknown_record_type(self):
        with self.assertRaisesRegex(ValueError, "RECORD_TYPE_MUST_BE_PRODUCT_OR_API"):
            GoogleOfficialCatalogDatabaseManager.normalize_records([], record_type="database")

    def test_requires_snapshot_id(self):
        with self.assertRaisesRegex(ValueError, "SNAPSHOT_ID_REQUIRED"):
            GoogleOfficialCatalogDatabaseManager().prepare_snapshot(" ", [], [])

    def test_requires_explicit_repository_for_persistence(self):
        manager = GoogleOfficialCatalogDatabaseManager()
        snapshot = manager.prepare_snapshot("snapshot-1", [], [])
        with self.assertRaisesRegex(RuntimeError, "DATABASE_REPOSITORY_NOT_CONFIGURED"):
            manager.save_snapshot(snapshot)

    def test_injected_repository_receives_validated_snapshot(self):
        class Repository:
            def save_snapshot(self, snapshot):
                return snapshot["snapshot_id"]

        manager = GoogleOfficialCatalogDatabaseManager(Repository())
        snapshot = manager.prepare_snapshot("snapshot-2", [], [])
        self.assertEqual(manager.save_snapshot(snapshot), "snapshot-2")


if __name__ == "__main__":
    unittest.main()
