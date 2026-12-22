"""Offline contract tests for the Google ENGINE ecosystem registry and service."""
import unittest
from types import SimpleNamespace

from .ecosystem_registry import EcosystemRegistry
from .ecosystem_service import EcosystemService
from .registry import EngineRegistry


class EngineEcosystemTests(unittest.TestCase):
    def test_ecosystem_registry_registers_and_normalizes_ids(self):
        registry = EcosystemRegistry()
        record = SimpleNamespace(canonical_id=" google-example ")
        self.assertIs(registry.register(record), record)
        self.assertIs(registry.get("google-example"), record)
        self.assertEqual(len(registry.list_entries()), 1)

    def test_ecosystem_registry_rejects_duplicate_ids(self):
        registry = EcosystemRegistry()
        registry.register(SimpleNamespace(canonical_id="google-example"))
        with self.assertRaisesRegex(ValueError, "DUPLICATE_CANONICAL_ID"):
            registry.register(SimpleNamespace(canonical_id="google-example"))

    def test_ecosystem_registry_rejects_invalid_ids(self):
        registry = EcosystemRegistry()
        for record in (
            SimpleNamespace(canonical_id=None),
            SimpleNamespace(canonical_id="  "),
            SimpleNamespace(),
        ):
            with self.subTest(record=record):
                with self.assertRaisesRegex(ValueError, "CANONICAL_ID"):
                    registry.register(record)

    def test_engine_registry_rejects_duplicate_and_invalid_keys(self):
        registry = EngineRegistry()
        value = object()
        self.assertIs(registry.register("engine-a", value), value)
        self.assertIs(registry.get(" engine-a "), value)
        with self.assertRaisesRegex(ValueError, "ALREADY_REGISTERED"):
            registry.register("engine-a", object())
        with self.assertRaisesRegex(ValueError, "ENGINE_ID_REQUIRED"):
            registry.register("  ", object())
        with self.assertRaisesRegex(TypeError, "ENGINE_ID_MUST_BE_STRING"):
            registry.register(None, object())

    def test_offline_status(self):
        service = EcosystemService(EcosystemRegistry())
        status = service.status()
        self.assertEqual(status["layer"], "ENGINE")
        self.assertEqual(status["mode"], "offline")
        self.assertFalse(status["live_access"])


if __name__ == "__main__":
    unittest.main()
