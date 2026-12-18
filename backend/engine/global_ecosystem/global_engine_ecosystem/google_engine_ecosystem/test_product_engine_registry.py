"""Offline tests for the shared 147-product Google ENGINE registry."""
import unittest

from .product_engine_registry import get_product_engine, list_product_engines


class GoogleProductEngineRegistryTests(unittest.TestCase):
    def test_registry_covers_all_catalogued_namespaces(self):
        rows = list_product_engines()
        self.assertEqual(len(rows), 147)
        self.assertEqual(len({row["product_id"] for row in rows}), 147)
        self.assertTrue(all(row["live_connection_verified"] is False for row in rows))
        self.assertTrue(all(row["implementation_status"] for row in rows))
        self.assertEqual(
            sum(row["implementation_status"] == "NO_RUNTIME_ADAPTER_NO_PUBLIC_API" for row in rows),
            9,
        )
        self.assertEqual(
            sum(row["implementation_status"] == "NO_RUNTIME_ADAPTER_RETIRED_OR_MERGED" for row in rows),
            3,
        )

    def test_documented_capability_requires_injected_handler(self):
        engine = get_product_engine("gmail")
        self.assertIn("CREATE_AND_SEND_MESSAGES_AND_DRAFTS", engine.capabilities)
        self.assertEqual(engine.health()["status"], "NOT_CONFIGURED")
        with self.assertRaisesRegex(RuntimeError, "HANDLER_NOT_CONFIGURED"):
            engine.execute("CREATE_AND_SEND_MESSAGES_AND_DRAFTS", {"to": "test@example.com"})

    def test_injected_handler_receives_only_declared_capability(self):
        calls = []
        engine = get_product_engine(
            "gmail",
            lambda capability, payload: calls.append((capability, payload)) or {"accepted": True},
        )
        result = engine.execute("CREATE_AND_SEND_MESSAGES_AND_DRAFTS", {"subject": "offline"})
        self.assertEqual(result, {"accepted": True})
        self.assertEqual(calls, [("CREATE_AND_SEND_MESSAGES_AND_DRAFTS", {"subject": "offline"})])
        self.assertIs(engine.health()["live_connection_verified"], False)

    def test_no_public_api_product_rejects_execution(self):
        rows = list_product_engines()
        no_api = next(row for row in rows if row["mapping_status"] == "NO_PUBLIC_API_DOCUMENTED")
        engine = get_product_engine(no_api["product_id"], lambda operation, payload: True)
        self.assertEqual(engine.capabilities, ())
        self.assertEqual(engine.health()["status"], "NO_DOCUMENTED_CAPABILITIES")
        self.assertIs(engine.health()["handler_configured"], True)
        self.assertIs(engine.health()["live_connection_verified"], False)
        with self.assertRaisesRegex(ValueError, "UNSUPPORTED_GOOGLE_PRODUCT_CAPABILITY"):
            engine.execute("ANY_OPERATION", {})

    def test_unknown_product_and_invalid_inputs_are_rejected(self):
        with self.assertRaisesRegex(KeyError, "UNKNOWN_GOOGLE_ENGINE_PRODUCT"):
            get_product_engine("not-a-google-product")
        engine = get_product_engine("gmail", lambda operation, payload: True)
        with self.assertRaisesRegex(ValueError, "CAPABILITY_REQUIRED"):
            engine.execute(" ")
        with self.assertRaisesRegex(ValueError, "PAYLOAD_MUST_BE_OBJECT"):
            engine.execute("CREATE_AND_SEND_MESSAGES_AND_DRAFTS", [])


if __name__ == "__main__":
    unittest.main()
