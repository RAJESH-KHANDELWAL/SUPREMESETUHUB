"""Tests for source-attributed Google CORE catalog records."""
import unittest
from .manager import GoogleOfficialCatalogManager
class Tests(unittest.TestCase):
 def test_catalogs_keep_official_sources(self):
  x=GoogleOfficialCatalogManager().list_catalogs()
  self.assertEqual(x["provider"],"GOOGLE"); self.assertGreaterEqual(len(x["catalogs"]),2)
  self.assertTrue(all(c["source_url"].startswith("https://") for c in x["catalogs"]))
 def test_legacy_and_canonical_product_fields_coexist(self):
  rows=GoogleOfficialCatalogManager().list_products(); self.assertTrue(rows)
  self.assertTrue(all(r["product_name"]==r["display_name"] and r["product_id"].startswith("google:") for r in rows))
  self.assertTrue(all(r["api_status"]=="NOT_ASSESSED" for r in rows))
 def test_lookup(self): self.assertIsNotNone(GoogleOfficialCatalogManager().get_product("Gmail"))
if __name__=="__main__": unittest.main()
