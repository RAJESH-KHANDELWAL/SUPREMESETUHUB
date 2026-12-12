import json,unittest
from pathlib import Path
class CatalogScopeTest(unittest.TestCase):
 def test_scope(self):
  d=json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
  self.assertTrue(d["product"]["name"]); self.assertTrue(d["official_sources"]); self.assertIn(d["mapping_status"], {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED", "NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"}); self.assertEqual(len(d["ecosystem"]),1)
if __name__=="__main__": unittest.main()
