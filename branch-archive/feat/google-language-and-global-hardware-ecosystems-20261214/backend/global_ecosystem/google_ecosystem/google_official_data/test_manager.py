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

    def test_api_discovery_state_is_honest(self):
        api = load_catalogs()["google_api_discovery_directory"]
        if api["snapshot_status"] == "LIVE_ENDPOINT_REGISTERED_PAYLOAD_NOT_CAPTURED":
            self.assertIsNone(api.get("count"))
            self.assertEqual(api["items"], [])
        else:
            self.assertEqual(api["snapshot_status"], "OFFICIAL_ENDPOINT_SNAPSHOT")
            self.assertEqual(api["count"], len(api["items"]))
            self.assertGreater(api["count"], 0)

if __name__ == "__main__":
    unittest.main()
