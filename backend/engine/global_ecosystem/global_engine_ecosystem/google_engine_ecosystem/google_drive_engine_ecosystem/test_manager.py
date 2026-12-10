import json
import unittest
from pathlib import Path

from .engine import ProviderEngine


class CatalogScopeTest(unittest.TestCase):
    def test_catalog_has_official_technical_evidence(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data["product"]["name"], "Google Drive")
        self.assertEqual(data["mapping_status"], "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")
        self.assertGreaterEqual(len(data["official_sources"]), 3)
        for source in data["official_sources"]:
            self.assertTrue(source["url"].startswith("https://"))
            self.assertEqual(source["source_owner"], "Google")
            self.assertTrue(source["evidence"].strip())

    def test_execution_boundary_does_not_claim_live_access(self):
        data = json.loads(Path(__file__).with_name("catalog_scope.json").read_text(encoding="utf-8"))
        boundary = data["execution_boundary"]
        self.assertEqual(boundary["adapter_status"], "INJECTABLE_HANDLER_NOT_CONFIGURED")
        self.assertFalse(boundary["live_connection_verified"])

    def test_engine_health_distinguishes_adapter_from_live_connection(self):
        self.assertEqual(ProviderEngine().health()["status"], "NOT_CONFIGURED")
        configured = ProviderEngine(lambda operation, payload: (operation, payload))
        health = configured.health()
        self.assertEqual(health["status"], "ADAPTER_CONFIGURED")
        self.assertTrue(health["dispatch_enabled"])
        self.assertFalse(health["live_connection_verified"])

    def test_execute_normalizes_operation_and_copies_payload(self):
        seen = {}
        def handler(operation, payload):
            seen["operation"] = operation
            seen["payload"] = payload
            return "ok"
        engine = ProviderEngine(handler)
        payload = {"q": "files"}
        self.assertEqual(engine.execute(" list ", payload), "ok")
        self.assertEqual(seen, {"operation": "list", "payload": {"q": "files"}})
        self.assertIsNot(seen["payload"], payload)

    def test_execute_rejects_invalid_operation_and_payload(self):
        engine = ProviderEngine(lambda operation, payload: None)
        with self.assertRaisesRegex(ValueError, "OPERATION_REQUIRED"):
            engine.execute(" ")
        with self.assertRaisesRegex(TypeError, "PAYLOAD_MUST_BE_A_DICTIONARY"):
            engine.execute("list", "invalid")

    def test_unconfigured_engine_cannot_execute(self):
        with self.assertRaisesRegex(RuntimeError, "HANDLER_NOT_CONFIGURED"):
            ProviderEngine().execute("list")

    def test_non_callable_handler_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "HANDLER_MUST_BE_CALLABLE"):
            ProviderEngine(object())


if __name__ == "__main__":
    unittest.main()


def test_handler_exception_is_propagated_and_health_does_not_claim_live_access():
    failure = RuntimeError("offline provider failure")

    def fail(_operation, _payload):
        raise failure

    engine = ProviderEngine(fail)
    try:
        engine.execute("request", {})
    except RuntimeError as exc:
        assert exc is failure
    else:
        raise AssertionError("Provider handler failures must propagate to the caller")

    health = engine.health()
    assert health["status"] == "ADAPTER_CONFIGURED"
    assert health["dispatch_enabled"] is True
    assert health["live_connection_verified"] is False
