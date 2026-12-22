"""Google Cloud inventory contract tests."""
import unittest
from .manager import GoogleCloudOfficialCatalogManager
class CatalogTests(unittest.TestCase):
 def test_count_and_unique_ids(self):
  rows=GoogleCloudOfficialCatalogManager().list_products(); self.assertGreater(len(rows),150); self.assertEqual(len({x["product_id"] for x in rows}),len(rows))
 def test_layer_status_is_not_invented(self):
  for x in GoogleCloudOfficialCatalogManager().list_products(): self.assertEqual(x["layer_applicability"]["API"],"NOT_ASSESSED")
if __name__=="__main__": unittest.main()
