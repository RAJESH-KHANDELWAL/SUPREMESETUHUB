import json
import unittest
from pathlib import Path

class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_source_and_unmapped_status(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data["product"]["name"])
        self.assertTrue(data["official_sources"])
        self.assertEqual(data["mapping_status"], "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED")
        self.assertEqual(len(data["ecosystem"]), 1)

if __name__ == "__main__":
    unittest.main()
