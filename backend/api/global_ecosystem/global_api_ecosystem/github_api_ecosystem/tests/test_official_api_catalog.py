import unittest
from ..official_api_catalog import list_official_api_surfaces, get_official_api_surface
from ..manager import get_manager

class OfficialApiCatalogTests(unittest.TestCase):
    def test_api_surface_catalog_has_unique_slugs(self):
        items=list_official_api_surfaces()
        slugs=[item["slug"] for item in items]
        self.assertGreaterEqual(len(items),10)
        self.assertEqual(len(slugs),len(set(slugs)))

    def test_rest_and_graphql_are_separate_surfaces(self):
        self.assertTrue(get_official_api_surface("rest")["source_format"].startswith("OpenAPI"))
        self.assertIn("GraphQL",get_official_api_surface("graphql")["name"])

    def test_manager_exposes_official_inventory_summary(self):
        summary=get_manager().official_api_summary()
        self.assertEqual(summary["official_api_surface_count"],len(list_official_api_surfaces()))
        self.assertGreaterEqual(summary["rest_resource_group_count"],25)
        self.assertFalse(summary["runtime_verified"])

    def test_catalog_does_not_claim_runtime_verification(self):
        self.assertTrue(all(item["status"]=="DOCUMENTED_NOT_RUNTIME_VERIFIED" for item in list_official_api_surfaces()))

if __name__ == "__main__":
    unittest.main()
