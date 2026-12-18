"""Contract tests for the Google ENGINE orchestration boundary."""
import unittest

from .ecosystem_registry import EcosystemRegistry
from .ecosystem_service import EcosystemService
from .orchestrator import EngineOrchestrator


class EngineOrchestratorTests(unittest.TestCase):
    def setUp(self):
        self.service = EcosystemService(EcosystemRegistry())

    def test_inspection_returns_service_snapshot(self):
        result = EngineOrchestrator(self.service).inspect()
        self.assertEqual(result["layer"], "ENGINE")
        self.assertEqual(result["mode"], "offline")
        self.assertFalse(result["live_access"])

    def test_health_does_not_claim_dispatch_without_adapter(self):
        result = EngineOrchestrator(self.service).health()
        self.assertTrue(result["inspection_enabled"])
        self.assertFalse(result["dispatch_enabled"])

    def test_dispatch_requires_explicit_adapter(self):
        with self.assertRaisesRegex(RuntimeError, "ENGINE_DISPATCHER_NOT_CONFIGURED"):
            EngineOrchestrator(self.service).dispatch("index")

    def test_dispatch_uses_injected_adapter_and_normalizes_input(self):
        calls = []
        orchestrator = EngineOrchestrator(
            self.service,
            lambda operation, payload: calls.append((operation, payload)) or {"accepted": True},
        )
        result = orchestrator.dispatch("  index  ", {"source": "local"})
        self.assertEqual(result, {"accepted": True})
        self.assertEqual(calls, [("index", {"source": "local"})])

    def test_rejects_invalid_service_and_dispatcher(self):
        with self.assertRaisesRegex(TypeError, "ENGINE_SERVICE_MUST_EXPOSE_STATUS"):
            EngineOrchestrator(object())
        with self.assertRaisesRegex(TypeError, "ENGINE_DISPATCHER_MUST_BE_CALLABLE"):
            EngineOrchestrator(self.service, dispatcher=object())

    def test_rejects_invalid_dispatch_inputs(self):
        orchestrator = EngineOrchestrator(self.service, lambda operation, payload: None)
        with self.assertRaisesRegex(ValueError, "VALID_ENGINE_OPERATION_REQUIRED"):
            orchestrator.dispatch(" ")
        with self.assertRaisesRegex(TypeError, "ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY"):
            orchestrator.dispatch("index", "invalid")


if __name__ == "__main__":
    unittest.main()
