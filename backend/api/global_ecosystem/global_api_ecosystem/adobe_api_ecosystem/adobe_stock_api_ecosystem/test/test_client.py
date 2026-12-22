"""Offline tests for Adobe Stock's mixed authentication and host behavior."""
import json
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import patch

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_stock_api_ecosystem.client import AdobeStockClient


class FakeToken:
    def get_access_token(self):
        return "test-token"


class FakeResponse:
    status = 200
    headers = {"Content-Type": "application/json"}
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self): return b'{"ok":true}'


class AdobeStockClientTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.client = AdobeStockClient(api_key="key", product="test-product", opener=self.fake_open)

    def fake_open(self, request, timeout=20):
        self.calls.append((request, timeout))
        return FakeResponse()

    def test_search_requires_identification_headers_without_bearer_by_default(self):
        result = self.client.request_operation("search_files_get", params={"search_parameters[ words ]": "tree"})
        request = self.calls[-1][0]
        self.assertEqual(result["body"], {"ok": True})
        self.assertEqual(request.get_header("X-api-key"), "key")
        self.assertEqual(request.get_header("X-product"), "test-product")
        self.assertIsNone(request.get_header("Authorization"))

    def test_search_can_opt_into_bearer(self):
        self.client.token_provider = FakeToken()
        self.client.request_operation("search_files_get", include_optional_bearer=True)
        self.assertEqual(self.calls[-1][0].get_header("Authorization"), "Bearer test-token")

    def test_license_operation_requires_bearer_and_never_retries(self):
        with self.assertRaisesRegex(ValueError, "bearer-token provider"):
            self.client.request_operation("content_license_get", params={"content_id": "123"})
        self.client.token_provider = FakeToken()
        self.client.request_operation("content_license_get", params={"content_id": "123"})
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(self.calls[-1][0].get_header("Authorization"), "Bearer test-token")

    def test_download_uses_exact_stock_url_token_query_and_no_auth_header(self):
        self.client.token_provider = FakeToken()
        url = "https://stock.adobe.com/Rest/Libraries/Download/123/1"
        self.client.request_operation("licensed_asset_download_get", download_url=url)
        request = self.calls[-1][0]
        self.assertIn("token=test-token", request.full_url)
        self.assertIsNone(request.get_header("Authorization"))
        self.assertIsNone(request.get_header("X-api-key"))

    def test_download_rejects_untrusted_host(self):
        self.client.token_provider = FakeToken()
        with self.assertRaisesRegex(ValueError, "exact HTTPS stock.adobe.com"):
            self.client.request_operation("licensed_asset_download_get", download_url="https://evil.example/Rest/Libraries/Download/1/1")

    def test_path_parameters_are_encoded(self):
        self.client.token_provider = FakeToken()
        self.client.request_operation("enterprise_report_csv_details_get", path_params={"enterprise_report_id": "a/b c"})
        self.assertIn("a%2Fb%20c", self.calls[-1][0].full_url)

    def test_post_body_requires_explicit_operation(self):
        with self.assertRaisesRegex(ValueError, "not both"):
            self.client.request_operation("content_license_post", json_body={"x": 1}, body=b"x")

    def test_catalog_count_and_unique_ids(self):
        contract = self.client._contract()
        self.assertEqual(contract["endpoint_catalog_count"], len(contract["endpoint_catalog"]))
        ids = [item["operation"] for item in contract["endpoint_catalog"]]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
