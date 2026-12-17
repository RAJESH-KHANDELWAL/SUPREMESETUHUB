"""Focused tests for the Google database catalog contract."""
import unittest
from .manager import GoogleOfficialCatalogDatabaseManager

class GoogleOfficialCatalogDatabaseManagerTest(unittest.TestCase):
    def test_normalizes_only_source_attributed_records(self):
        manager = GoogleOfficialCatalogDatabaseManager()
        rows = manager.normalize_records([
            {"product_name": "Drive", "source_url": "https://about.google/products/"},
            {"product_name": "Fake", "source_url": "not-a-url"},
            {"product_name": "Drive", "source_url": "https://about.google/products/"},
        ], record_type="product")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["provider"], "GOOGLE")

    def test_requires_repository_for_persistence(self):
        manager = GoogleOfficialCatalogDatabaseManager()
        snapshot = manager.prepare_snapshot("snapshot-1", [], [])
        with self.assertRaises(RuntimeError):
            manager.save_snapshot(snapshot)

if __name__ == "__main__":
    unittest.main()
