"""Offline validation for this Google ENGINE namespace."""
import json
import unittest
from pathlib import Path

from .engine import ProviderEngine

ROOT = Path(__file__).resolve().parent


class NamespaceCatalogTest(unittest.TestCase):
    def test_catalog_scope_has_product_and_evidence(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertTrue(data.get("product", {}).get("name"))
        self.assertIn("engine", data.get("ecosystem", []))
        self.assertTrue(data.get("official_sources"), "official source evidence must be recorded")
        self.assertEqual(data.get("mapping_status"), "OFFICIAL_TECHNICAL_EVIDENCE_FOUND")

    def test_resource_count_is_explicitly_documented_not_an_engine_component_count(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertEqual(data.get("inventory_count"), 8)
        note = data.get("count_note", "")
        self.assertIn("official API reference resource groups", note)
        self.assertIn("not a count of engine components", note)

    def test_no_live_provider_access_is_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn("classification_note", data)
        self.assertNotIn("live_connection_verified", data)
        self.assertNotIn("live_integration_verified", data)


class ProviderEngineBoundaryTest(unittest.TestCase):
    def test_unconfigured_engine_does_not_dispatch_or_claim_live_connection(self):
        engine = ProviderEngine()
        health = engine.health()
        self.assertEqual(health["status"], "NOT_CONFIGURED")
        self.assertFalse(health["dispatch_enabled"])
        self.assertFalse(health["live_connection_verified"])
        with self.assertRaisesRegex(RuntimeError, "GOOGLE_CALENDAR_ENGINE_HANDLER_NOT_CONFIGURED"):
            engine.execute("events.list")

    def test_handler_and_payload_are_validated_and_copied(self):
        calls = []
        engine = ProviderEngine(lambda operation, payload: calls.append((operation, payload)) or {"ok": True})
        payload = {"maxResults": 5}
        self.assertEqual(engine.execute(" events.list ", payload), {"ok": True})
        self.assertEqual(calls, [("events.list", {"maxResults": 5})])
        self.assertIsNot(calls[0][1], payload)
        with self.assertRaisesRegex(ValueError, "GOOGLE_CALENDAR_ENGINE_OPERATION_REQUIRED"):
            engine.execute(" ")
        with self.assertRaisesRegex(TypeError, "GOOGLE_CALENDAR_ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY"):
            engine.execute("events.list", [])
        with self.assertRaisesRegex(TypeError, "GOOGLE_CALENDAR_ENGINE_HANDLER_MUST_BE_CALLABLE"):
            ProviderEngine(handler="not-callable")


if __name__ == "__main__":
    unittest.main()
