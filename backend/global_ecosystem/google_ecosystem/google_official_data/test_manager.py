import unittest
from manager import status, load_catalogs

class OfficialCatalogueManagerTest(unittest.TestCase):
    def test_four_sources_are_registered(self):
        result = status()
        self.assertEqual(result["catalogue_count"], 4)
        self.assertIsNone(result["single_google_wide_total"])

    def test_source_counts_remain_separate(self):
        result = status()["source_scoped_counts"]
        self.assertEqual(result["google_products_directory"], 109)
        self.assertEqual(result["google_cloud_commercial_visible_partial_entries"], 79)
        self.assertEqual(result["google_cloud_documentation_entries"], 188)
        self.assertIsNone(result["google_api_discovery_entries"])

    def test_api_discovery_not_misreported_as_zero_apis(self):
        api = load_catalogs()["google_api_discovery_directory"]
        self.assertEqual(api["snapshot_status"], "LIVE_ENDPOINT_REGISTERED_PAYLOAD_NOT_CAPTURED")
        self.assertEqual(api["items"], [])

if __name__ == "__main__":
    unittest.main()
