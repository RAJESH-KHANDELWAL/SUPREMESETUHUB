import re
import unittest
from pathlib import Path
from ..official_api_catalog import list_official_api_surfaces, list_rest_resource_groups

class OfficialApiInventoryDocumentTests(unittest.TestCase):
    def test_document_covers_every_catalogued_surface(self):
        root = Path(__file__).resolve().parents[1]
        doc = (root / "OFFICIAL_API_INVENTORY.md").read_text(encoding="utf-8")
        for item in list_official_api_surfaces():
            self.assertIn("`" + item["slug"] + "`", doc)
        self.assertIn("12 catalogue entries", doc)

    def test_document_covers_every_rest_resource_group(self):
        root = Path(__file__).resolve().parents[1]
        doc = (root / "OFFICIAL_API_INVENTORY.md").read_text(encoding="utf-8")
        groups = list_rest_resource_groups()
        self.assertEqual(len(groups), 29)
        for item in groups:
            self.assertIn("`" + item["slug"] + "`", doc)
        self.assertIn("29 catalogue entries", doc)

if __name__ == "__main__":
    unittest.main()
