"""Offline Adobe Analytics API 2.0 contract checks; no credentials/network required."""
import json
import unittest
from pathlib import Path

class AdobeAnalyticsContractTests(unittest.TestCase):
    def setUp(self):
        self.contract=json.loads((Path(__file__).parents[1]/"api_contract.json").read_text(encoding="utf-8"))
    def test_family_version_and_readiness(self):
        self.assertEqual(self.contract["provider"],"adobe")
        self.assertEqual(self.contract["family_id"],"analytics")
        self.assertEqual(self.contract["api_version"],"2.0")
        self.assertFalse(self.contract["live_connection_verified"])
        self.assertFalse(self.contract["entitlement_verified"])
    def test_endpoint_records_are_official_and_counted(self):
        endpoints=self.contract["endpoint_catalog"]
        self.assertEqual(len(endpoints),self.contract["endpoint_catalog_count"])
        for item in endpoints:
            self.assertIn(item["method"],{"GET","POST","PUT","PATCH","DELETE"})
            self.assertTrue(item["path"].startswith("/"))
            self.assertTrue(item["source_url"].startswith("https://developer.adobe.com/analytics-apis/"))
            self.assertIs(item["verified_against_official_docs"],True)
    def test_no_retired_14_or_wsse_routes(self):
        self.assertTrue(all("/1.4/" not in item["path"] for item in self.contract["endpoint_catalog"]))
        self.assertNotIn("WSSE",self.contract["authentication"])

if __name__=="__main__": unittest.main()
