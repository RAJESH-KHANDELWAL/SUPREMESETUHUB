"""Tests for contract-driven Adobe API operation dispatch."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.client import AdobeApiClient


class ContractOperationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.contract = Path(self.temp.name) / "api_contract.json"
        self.contract.write_text(json.dumps({
            "endpoint_catalog": [
                {"operation": "Get agreement", "method": "GET", "path": "/api/v6/agreements/{agreementId}"},
                {"operation": "Create agreement", "method": "POST", "path": "/api/v6/agreements"},
            ]
        }), encoding="utf-8")
        self.client = AdobeApiClient.__new__(AdobeApiClient)
        self.calls = []
        self.client.request = lambda *args, **kwargs: self.calls.append((args, kwargs)) or {"ok": True}

    def tearDown(self):
        self.temp.cleanup()

    def test_resolves_catalog_path_and_encodes_path_parameter(self):
        result = self.client.request_catalog_operation(
            str(self.contract), "Get agreement", path_params={"agreementId": "a/b c"}
        )
        self.assertEqual(result, {"ok": True})
        self.assertEqual(self.calls[0][0], ("GET", "/api/v6/agreements/a%2Fb%20c"))

    def test_rejects_missing_path_parameter(self):
        with self.assertRaisesRegex(ValueError, "Path parameter mismatch"):
            self.client.request_catalog_operation(str(self.contract), "Get agreement")

    def test_rejects_json_body_for_get(self):
        with self.assertRaisesRegex(ValueError, "do not accept a JSON body"):
            self.client.request_catalog_operation(
                str(self.contract), "Get agreement",
                path_params={"agreementId": "123"}, json_body={"unexpected": True}
            )

    def test_dispatches_post_body(self):
        self.client.request_catalog_operation(
            str(self.contract), "Create agreement", json_body={"name": "test"}
        )
        self.assertEqual(self.calls[0][0], ("POST", "/api/v6/agreements"))
        self.assertEqual(self.calls[0][1]["json_body"], {"name": "test"})


if __name__ == "__main__":
    unittest.main()
