"""Contract tests for Google Engine runtime and provider execution boundary."""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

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
        self.assertFalse(health["handler_dispatch_configured"])
        self.assertFalse(health["live_connection_verified"])
        self.assertEqual(health["registered_operation_count"], 0)

    def test_register_and_execute_success(self):
        runtime = GoogleEngineRuntime()
        runtime.register("echo", lambda payload: payload)
        health = runtime.health()
        self.assertEqual(health["status"], "HANDLERS_REGISTERED")
        self.assertTrue(health["execution_enabled"])
        self.assertTrue(health["handler_dispatch_configured"])
        self.assertFalse(health["live_connection_verified"])
        result = runtime.execute("echo", {"message": "hello"})
        self.assertEqual(result["status"], "SUCCEEDED")
        self.assertEqual(result["output"], {"message": "hello"})
        self.assertEqual(result["layer"], "ENGINE")

    def test_failed_execution_does_not_persist_sensitive_exception_text(self):
        runtime = GoogleEngineRuntime()
        secret = "Bearer highly-sensitive-token"

        def fail(_payload):
            raise ValueError(secret)

        runtime.register("fail", fail)
        result = runtime.execute("fail")
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["error"]["type"], "ValueError")
        self.assertEqual(result["error"]["message"], "HANDLER_EXECUTION_FAILED")
        self.assertNotIn(secret, str(result))

    def test_execution_is_persisted_and_retrievable(self):
        storage = MemoryStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        runtime.register("echo", lambda payload: payload)
        result = runtime.execute("echo", {"n": 1})
        self.assertEqual(result["output"], {"n": 1})
        persisted = runtime.get_execution(result["execution_id"])
        self.assertEqual(persisted["status"], "SUCCEEDED")
        self.assertEqual(persisted["operation"], "echo")
        self.assertNotIn("output", persisted)

    def test_failed_execution_persists_safe_failure_metadata(self):
        storage = MemoryStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        secret = "Bearer highly-sensitive-token"

        def fail(_payload):
            raise RuntimeError(secret)

        runtime.register("fail", fail)
        result = runtime.execute("fail")
        persisted = runtime.get_execution(result["execution_id"])
        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(persisted["status"], "FAILED")
        self.assertEqual(persisted["error"]["type"], "RuntimeError")
        self.assertEqual(persisted["error"]["message"], "HANDLER_EXECUTION_FAILED")
        self.assertNotIn(secret, str(persisted))
        self.assertNotIn("output", persisted)

    def test_storage_write_failure_is_propagated(self):
        class FailingStorage:
            def put(self, _collection, _key, _value):
                raise OSError("storage unavailable")

            def get(self, _collection, _key):
                return None

        runtime = GoogleEngineRuntime(storage=FailingStorage())
        runtime.register("echo", lambda payload: payload)
        with self.assertRaisesRegex(OSError, "storage unavailable"):
            runtime.execute("echo", {"safe": True})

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

    def test_concurrent_duplicate_registration_has_exactly_one_winner(self):
        runtime = GoogleEngineRuntime()
        barrier = Barrier(12)

        def register_same_operation(_):
            barrier.wait()
            try:
                runtime.register("shared", lambda payload: payload)
                return "registered"
            except ValueError as exc:
                if "ALREADY_REGISTERED" not in str(exc):
                    raise
                return "duplicate"

        with ThreadPoolExecutor(max_workers=12) as pool:
            outcomes = list(pool.map(register_same_operation, range(12)))

        self.assertEqual(outcomes.count("registered"), 1)
        self.assertEqual(outcomes.count("duplicate"), 11)
        self.assertEqual(runtime.health()["registered_operation_count"], 1)

    def test_concurrent_executions_persist_isolated_metadata(self):
        storage = MemoryStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        worker_count = 8
        barrier = Barrier(worker_count)

        def echo_after_barrier(payload):
            barrier.wait()
            return payload

        runtime.register("parallel-echo", echo_after_barrier)
        payloads = [{"worker": index} for index in range(worker_count)]

        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            results = list(
                pool.map(lambda payload: runtime.execute("parallel-echo", payload), payloads)
            )

        execution_ids = {result["execution_id"] for result in results}
        self.assertEqual(len(execution_ids), worker_count)
        self.assertEqual(len(storage.records), worker_count)
        self.assertEqual(
            {str(result["output"]) for result in results},
            {str(payload) for payload in payloads},
        )
        for result in results:
            persisted = runtime.get_execution(result["execution_id"])
            self.assertEqual(persisted["status"], "SUCCEEDED")
            self.assertEqual(persisted["operation"], "parallel-echo")
            self.assertNotIn("output", persisted)

    def test_concurrent_success_and_failure_persist_isolated_safe_metadata(self):
        storage = MemoryStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        worker_count = 8
        barrier = Barrier(worker_count)
        secret = "Bearer concurrent-sensitive-token"

        def mixed_handler(payload):
            barrier.wait()
            if payload["should_fail"]:
                raise RuntimeError(f"{secret}: worker={payload['worker']}")
            return {"worker": payload["worker"]}

        runtime.register("parallel-mixed", mixed_handler)
        payloads = [
            {"worker": index, "should_fail": index % 2 == 1}
            for index in range(worker_count)
        ]

        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            results = list(
                pool.map(lambda payload: runtime.execute("parallel-mixed", payload), payloads)
            )

        self.assertEqual(len({result["execution_id"] for result in results}), worker_count)
        self.assertEqual(len(storage.records), worker_count)
        for payload, result in zip(payloads, results):
            persisted = runtime.get_execution(result["execution_id"])
            self.assertEqual(persisted["operation"], "parallel-mixed")
            self.assertNotIn("output", persisted)
            self.assertNotIn(secret, str(persisted))
            if payload["should_fail"]:
                self.assertEqual(result["status"], "FAILED")
                self.assertEqual(persisted["status"], "FAILED")
                self.assertEqual(persisted["error"]["type"], "RuntimeError")
                self.assertEqual(
                    persisted["error"]["message"], "HANDLER_EXECUTION_FAILED"
                )
            else:
                self.assertEqual(result["status"], "SUCCEEDED")
                self.assertEqual(result["output"], {"worker": payload["worker"]})
                self.assertEqual(persisted["status"], "SUCCEEDED")
                self.assertNotIn("error", persisted)

    def test_concurrent_storage_failure_does_not_block_other_persistence(self):
        from threading import Lock

        class FailOneWriteStorage(MemoryStorage):
            def __init__(self):
                super().__init__()
                self._write_lock = Lock()
                self._failed_once = False

            def put(self, collection, key, value):
                with self._write_lock:
                    if not self._failed_once:
                        self._failed_once = True
                        raise OSError("storage unavailable for one execution")
                    super().put(collection, key, value)

        storage = FailOneWriteStorage()
        runtime = GoogleEngineRuntime(storage=storage)
        worker_count = 8
        barrier = Barrier(worker_count)

        def echo_after_barrier(payload):
            barrier.wait()
            return payload

        runtime.register("parallel-storage", echo_after_barrier)
        payloads = [{"worker": index} for index in range(worker_count)]

        def execute_and_capture(payload):
            try:
                return runtime.execute("parallel-storage", payload)
            except OSError as exc:
                return exc

        with ThreadPoolExecutor(max_workers=worker_count) as pool:
            outcomes = list(pool.map(execute_and_capture, payloads))

        failures = [outcome for outcome in outcomes if isinstance(outcome, OSError)]
        successes = [outcome for outcome in outcomes if isinstance(outcome, dict)]
        self.assertEqual(len(failures), 1)
        self.assertEqual(str(failures[0]), "storage unavailable for one execution")
        self.assertEqual(len(successes), worker_count - 1)
        self.assertEqual(len({result["execution_id"] for result in successes}), len(successes))
        self.assertEqual(len(storage.records), worker_count - 1)
        for result in successes:
            self.assertEqual(result["status"], "SUCCEEDED")
            persisted = runtime.get_execution(result["execution_id"])
            self.assertEqual(persisted["status"], "SUCCEEDED")
            self.assertEqual(persisted["operation"], "parallel-storage")
            self.assertNotIn("output", persisted)

    def test_handler_runs_outside_registry_lock(self):
        runtime = GoogleEngineRuntime()
        runtime.register("slow", lambda payload: payload)
        result = runtime.execute("slow", {"ok": True})
        self.assertEqual(result["status"], "SUCCEEDED")
        runtime.register("after-execution", lambda payload: payload)
        self.assertEqual(runtime.health()["registered_operation_count"], 2)

    def test_provider_engine_readiness_and_validation(self):
        engine = ProviderEngine()
        health = engine.health()
        self.assertEqual(health["status"], "NOT_CONFIGURED")
        self.assertFalse(health["handler_dispatch_configured"])
        self.assertFalse(health["live_connection_verified"])
        with self.assertRaisesRegex(RuntimeError, "NOT_CONFIGURED"):
            engine.execute("search")
        configured = ProviderEngine(lambda operation, payload: (operation, payload))
        configured_health = configured.health()
        self.assertEqual(configured_health["status"], "HANDLER_CONFIGURED")
        self.assertTrue(configured_health["handler_dispatch_configured"])
        self.assertFalse(configured_health["live_connection_verified"])
        self.assertEqual(configured.execute(" search ", {"q": "google"}), ("search", {"q": "google"}))


if __name__ == "__main__":
    unittest.main()
