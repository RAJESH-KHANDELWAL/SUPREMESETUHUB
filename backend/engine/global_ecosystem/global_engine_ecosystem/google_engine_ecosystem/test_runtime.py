"""Contract tests for Google Engine runtime and provider execution boundary."""
import unittest

from .engine import ProviderEngine
from .runtime import GoogleEngineRuntime


class MemoryStorage:
    def __init__(self):
        self.records = {}

    def put(self, collection, key, value):
        self.records[(collection, key)] = value

    def get(self, collection, key):
        return self.records.get((collection, key))


class GoogleEngineRuntimeTests(unittest.TestCase):
    def test_unconfigured_runtime_is_not_ready(self):
        health = GoogleEngineRuntime().health()
        self.assertEqual(health["status"], "NOT_CONFIGURED")
        self.assertFalse(health["execution_enabled"])

    def test_register_and_execute_success(self):
        runtime = GoogleEngineRuntime()
        runtime.register("echo", lambda payload: payload)
        result = runtime.execute("echo", {"message": "hello"})
        self.assertEqual(result["status"], "SUCCEEDED")
        self.assertEqual(result["output"], {"message": "hello"})
        self.assertEqual(result["layer"], "ENGINE")

    def test_failed_execution_is_recorded_without_losing_failure_details(self):
        runtime = GoogleEngineRuntime()
        def fail(_payload):
            raise ValueError("expected failure")
        runtime.register("fail", fail)
        result = runtime.execute("fail")
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["error"]["type"], "ValueError")
        self.assertEqual(result["error"]["message"], "expected failure")

    def test_execution_is_persisted_and_retrievable(self):
        storage = MemoryStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        runtime.register("echo", lambda payload: payload)
        result = runtime.execute("echo", {"n": 1})
        self.assertEqual(runtime.get_execution(result["execution_id"]), result)

    def test_invalid_storage_adapter_is_rejected(self):
        with self.assertRaisesRegex(TypeError, "STORAGE_ADAPTER"):
            GoogleEngineRuntime(storage=object())

    def test_invalid_payload_is_rejected(self):
        runtime = GoogleEngineRuntime()
        runtime.register("echo", lambda payload: payload)
        with self.assertRaisesRegex(TypeError, "PAYLOAD"):
            runtime.execute("echo", "not-a-dict")

    def test_duplicate_operation_is_rejected(self):
        runtime = GoogleEngineRuntime()
        runtime.register("echo", lambda payload: payload)
        with self.assertRaisesRegex(ValueError, "ALREADY_REGISTERED"):
            runtime.register("echo", lambda payload: payload)

    def test_provider_engine_readiness_and_validation(self):
        engine = ProviderEngine()
        self.assertEqual(engine.health()["status"], "NOT_CONFIGURED")
        with self.assertRaisesRegex(RuntimeError, "NOT_CONFIGURED"):
            engine.execute("search")
        configured = ProviderEngine(lambda operation, payload: (operation, payload))
        self.assertEqual(configured.health()["status"], "READY")
        self.assertEqual(configured.execute(" search ", {"q": "google"}), ("search", {"q": "google"}))


if __name__ == "__main__":
    unittest.main()
