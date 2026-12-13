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
        self.assertTrue(data.get("mapping_status"), "technical mapping status must be explicit")

    def test_no_live_provider_access_is_claimed(self):
        data = json.loads((ROOT / "catalog_scope.json").read_text(encoding="utf-8"))
        self.assertIn("classification_note", data)
        self.assertIsNone(data.get("inventory_count"), "unverified component counts must remain unset")


class ProviderEngineBoundaryTest(unittest.TestCase):
    def test_unconfigured_engine_does_not_dispatch_or_claim_live_connection(self):
        engine = ProviderEngine()
        health = engine.health()
        self.assertEqual(health["status"], "NOT_CONFIGURED")
        self.assertFalse(health["dispatch_enabled"])
        self.assertFalse(health["live_connection_verified"])
        with self.assertRaisesRegex(RuntimeError, "GOOGLE_DRIVE_ENGINE_HANDLER_NOT_CONFIGURED"):
            engine.execute("files.list")

    def test_handler_and_payload_are_validated_and_copied(self):
        calls = []
        engine = ProviderEngine(lambda operation, payload: calls.append((operation, payload)) or {"ok": True})
        payload = {"pageSize": 10}
        self.assertEqual(engine.execute(" files.list ", payload), {"ok": True})
        self.assertEqual(calls, [("files.list", {"pageSize": 10})])
        self.assertIsNot(calls[0][1], payload)
        with self.assertRaisesRegex(ValueError, "GOOGLE_DRIVE_ENGINE_OPERATION_REQUIRED"):
            engine.execute(" ")
        with self.assertRaisesRegex(TypeError, "GOOGLE_DRIVE_ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY"):
            engine.execute("files.list", [])
        with self.assertRaisesRegex(TypeError, "GOOGLE_DRIVE_ENGINE_HANDLER_MUST_BE_CALLABLE"):
            ProviderEngine(handler="not-callable")


if __name__ == "__main__":
    unittest.main()
