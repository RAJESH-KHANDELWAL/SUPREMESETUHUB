import json
import unittest
from pathlib import Path

class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_source_and_unmapped_status(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data["product"]["name"])
        self.assertTrue(data["official_sources"])
        self.assertIn(data["mapping_status"], {"OFFICIAL_TECHNICAL_EVIDENCE_FOUND", "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED", "NO_PUBLIC_API_DOCUMENTED", "PRODUCT_RETIRED_OR_MERGED"})
        self.assertEqual(len(data["ecosystem"]), 1)

if __name__ == "__main__":
    unittest.main()
