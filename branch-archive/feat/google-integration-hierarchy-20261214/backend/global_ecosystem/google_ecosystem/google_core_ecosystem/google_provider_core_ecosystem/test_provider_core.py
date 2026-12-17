"""Offline tests for the Google Provider CORE official-data boundary."""
import json
import unittest
from pathlib import Path

from .manager import ROOT, validate


class GoogleProviderCoreTest(unittest.TestCase):
    def test_official_catalog_validates(self):
        result = validate()
        self.assertEqual(result["provider"], "Google")
        self.assertEqual(result["status"], "official_source_catalog_valid")
        self.assertEqual(result["record_count"], 6)
        self.assertEqual(result["completeness"], "partial")
        self.assertFalse(result["live_google_connection_verified"])

    def test_sources_are_google_owned_https(self):
        data = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        self.assertTrue(data["sources"])
        for source in data["sources"]:
            self.assertEqual(source["owner"], "Google")
            self.assertTrue(source["url"].startswith("https://"))

    def test_product_records_have_official_source_references(self):
        sources = json.loads((ROOT / "official_sources.json").read_text(encoding="utf-8"))
        catalog = json.loads((ROOT / "provider_catalog.json").read_text(encoding="utf-8"))
        known = {item["source_id"] for item in sources["sources"]}
        for record in catalog["records"]:
            self.assertTrue(record["official_url"].startswith("https://"))
            self.assertTrue(set(record["source_ids"]).issubset(known))
            self.assertEqual(record["lifecycle_status"], "unknown")
            self.assertEqual(record["country_availability"], "unknown")


if __name__ == "__main__":
    unittest.main()
