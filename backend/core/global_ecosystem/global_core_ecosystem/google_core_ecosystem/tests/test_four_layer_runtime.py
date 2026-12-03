"""Unit tests for the four-layer Google runtime composition."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.client import GoogleAPIClient
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.contracts import TenantContext
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.runtime import GoogleEcosystemRuntime
from backend.engine.global_ecosystem.global_engine_ecosystem.google_engine_ecosystem.runtime import GoogleEngineRuntime
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.local_store import LocalJSONStore


class _CoreManager:
    def get_product(self, product_id):
        return {"ecosystem_id": product_id} if product_id == "GOOGLE-GMAIL-CORE-ECOSYSTEM" else None


class FourLayerRuntimeTests(unittest.TestCase):
    def test_api_request_flows_through_all_four_layers(self):
        calls = []

        def transport(method, url, headers, body, timeout):
            calls.append((method, url, headers, body, timeout))
            return {"status_code": 200, "headers": {}, "body": {"id": "message-1"}}

        with tempfile.TemporaryDirectory() as directory:
            storage = LocalJSONStore(Path(directory))
            api = GoogleAPIClient(lambda: "test-token", transport=transport)
            engine = GoogleEngineRuntime(storage)
            runtime = GoogleEcosystemRuntime(_CoreManager(), api, engine, storage)
            result = runtime.execute_api_request(
                TenantContext("tenant-1", "actor-1"),
                "GOOGLE-GMAIL-CORE-ECOSYSTEM",
                method="POST",
                url="https://gmail.googleapis.com/gmail/v1/users/me/messages/send",
                body={"raw": "dGVzdA"},
            )
            self.assertTrue(result.success)
            self.assertEqual(calls[0][0], "POST")
            self.assertEqual(calls[0][2]["Authorization"], "Bearer test-token")
            execution_id = result.data["execution"]["execution_id"]
            self.assertEqual(storage.get("google-engine-executions", execution_id)["status"], "SUCCEEDED")

    def test_api_client_rejects_non_google_host(self):
        client = GoogleAPIClient(lambda: "test-token", transport=lambda *args: {})
        with self.assertRaises(ValueError):
            client.request("GET", "https://example.com/data")

    def test_storage_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            store = LocalJSONStore(directory)
            with self.assertRaises(ValueError):
                store.put("../escape", "record", {"x": 1})


if __name__ == "__main__":
    unittest.main()
