"""Tests for the Google Core official catalog facade."""
import unittest
from .manager import GoogleOfficialCatalogManager

class GoogleOfficialCatalogManagerTest(unittest.TestCase):
    def test_catalogs_are_source_attributed(self):
        result = GoogleOfficialCatalogManager().list_catalogs()
        self.assertEqual(result["provider"], "GOOGLE")
        self.assertGreaterEqual(len(result["catalogs"]), 2)
        self.assertTrue(all(item["source_url"].startswith("https://") for item in result["catalogs"]))

    def test_product_records_do_not_claim_api_verification(self):
        rows = GoogleOfficialCatalogManager().list_products()
        self.assertTrue(rows)
        self.assertTrue(all(row["api_status"] == "NOT_ASSESSED" for row in rows))

if __name__ == "__main__":
    unittest.main()
