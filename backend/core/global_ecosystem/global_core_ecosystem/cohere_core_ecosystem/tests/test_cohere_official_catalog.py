"""Regression tests for the Cohere official inventory snapshot."""
import unittest

from ..cohere_official_catalog import get_catalog


class CohereOfficialCatalogTests(unittest.TestCase):
    def test_catalog_has_sources_and_nonempty_inventory(self):
        catalog = get_catalog()
        self.assertTrue(catalog["sources"]["products"].startswith("https://cohere.com/"))
        self.assertGreater(catalog["product_count"], 0)
        self.assertGreater(catalog["model_count"], 0)
        self.assertGreater(catalog["api_endpoint_count"], 0)

    def test_documented_v2_endpoints_are_distinct(self):
        catalog = get_catalog()
        paths = [item["path"] for item in catalog["api_endpoints"]]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertIn("/v2/chat", paths)
        self.assertIn("/v2/parse", paths)
        self.assertIn("/v2/audio/transcriptions", paths)

    def test_model_family_map_is_defensive(self):
        first = get_catalog()
        first["model_families"]["command"].clear()
        second = get_catalog()
        self.assertTrue(second["model_families"]["command"])


if __name__ == "__main__":
    unittest.main()
