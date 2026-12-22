"""Offline Adobe Stock contract tests; no Adobe credentials or network calls."""
import json
import unittest
from pathlib import Path

class AdobeStockContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads((Path(__file__).parents[1] / "api_contract.json").read_text(encoding="utf-8"))

    def test_family_identity_and_readiness_are_truthful(self):
        self.assertEqual(self.contract["provider"], "adobe")
        self.assertEqual(self.contract["family_id"], "stock")
        self.assertFalse(self.contract["live_connection_verified"])
        self.assertFalse(self.contract["entitlement_verified"])

    def test_catalog_count_and_method_path_records(self):
        catalog = self.contract["endpoint_catalog"]
        self.assertEqual(len(catalog), 14)
        self.assertEqual(self.contract["endpoint_catalog_count"], 14)
        self.assertEqual(len({item["operation"] for item in catalog}), 14)
        self.assertEqual({m: sum(item["method"] == m for item in catalog) for m in ("GET", "POST", "DELETE")},
                         {"GET": 10, "POST": 3, "DELETE": 1})
        self.assertEqual(len({(item["base_url"], item["path"]) for item in catalog}), 10)

    def test_every_operation_is_source_attributed(self):
        for item in self.contract["endpoint_catalog"]:
            self.assertIn(item["method"], {"GET", "POST", "DELETE"})
            self.assertTrue(item["path"].startswith("/"))
            self.assertTrue(item["source_url"].startswith("https://developer.adobe.com/"))
            self.assertIs(item["verified_against_official_docs"], True)

    def test_sensitive_operations_are_not_auto_retried(self):
        by_name = {item["operation"]: item for item in self.contract["endpoint_catalog"]}
        for name in ("content_license_get", "content_license_post", "enterprise_report_csv_create_post",
                     "enterprise_report_csv_delete", "licensed_asset_download_get"):
            self.assertFalse(by_name[name]["automatic_retry_allowed"])

    def test_authentication_boundary_is_explicit(self):
        access = self.contract["access_restrictions"]
        self.assertIn("x-api-key", access["required_headers"])
        self.assertIn("x-Product", access["required_headers"])
        self.assertIn("content_license_get", access["bearer_token_required_for"])
        self.assertIn("search_files_get", access["bearer_token_optional_for"])

if __name__ == "__main__":
    unittest.main()
