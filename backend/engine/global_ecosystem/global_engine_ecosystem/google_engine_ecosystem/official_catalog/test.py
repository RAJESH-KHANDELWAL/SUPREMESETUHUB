"""Tests for deterministic Google catalog ingestion preparation."""
import unittest
from .manager import GoogleOfficialCatalogEngine

class GoogleOfficialCatalogEngineTest(unittest.TestCase):
    def test_builds_source_attributed_batch_without_guessing_relationships(self):
        batch = GoogleOfficialCatalogEngine().prepare_batch(
            [{"product_name": "Gmail", "source_url": "https://about.google/products/"}],
            [{"api_id": "gmail:v1", "source_url": "https://www.googleapis.com/discovery/v1/apis"}],
        )
        self.assertTrue(batch["ready_for_storage"])
        self.assertFalse(batch["product_api_relationships_inferred"])
        self.assertEqual(batch["counts"], {"products": 1, "apis": 1})
        self.assertEqual(len(batch["sources"]), 2)

    def test_duplicate_ids_are_reported(self):
        batch = GoogleOfficialCatalogEngine().prepare_batch([{"product_name": "Gmail"}, {"product_name": "Gmail"}], [])
        self.assertFalse(batch["ready_for_storage"])
        self.assertTrue(batch["validation_errors"])

if __name__ == "__main__":
    unittest.main()
