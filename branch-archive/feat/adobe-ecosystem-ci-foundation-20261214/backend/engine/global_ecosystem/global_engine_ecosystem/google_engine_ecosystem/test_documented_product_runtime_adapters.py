"""Offline coverage for the 132 documentation-only Google product adapters."""
import importlib
import unittest

from .documented_product_runtime_adapters import (
    get_documented_product_adapter,
    health_all,
    list_documented_product_adapters,
)


class DocumentedProductRuntimeAdaptersTests(unittest.TestCase):
    def test_exactly_132_documentation_only_products_are_registered(self):
        rows = list_documented_product_adapters()
        self.assertEqual(len(rows), 132)
        self.assertEqual(len({row["product_id"] for row in rows}), 132)
        self.assertTrue(all(row["implementation_status"] == "DOCUMENTATION_ONLY_NO_RUNTIME_ADAPTER_CLAIMED" for row in rows))

    def test_every_product_has_an_importable_package_level_runtime_adapter(self):
        rows = list_documented_product_adapters()
        self.assertEqual(len(rows), 132)
        for row in rows:
            with self.subTest(product_id=row["product_id"], folder=row["folder"]):
                module = importlib.import_module(
                    f".{row['folder']}.runtime_adapter",
                    package=__package__,
                )
                self.assertEqual(module.PRODUCT_ID, row["product_id"])
                self.assertEqual(module.PACKAGE, row["folder"])
                disconnected = module.health()
                self.assertEqual(disconnected["status"], "NOT_CONFIGURED")
                self.assertIs(disconnected["live_connection_verified"], False)

                calls = []
                def handler(capability, payload):
                    calls.append((capability, payload))
                    return {"accepted": capability, "payload": payload}

                engine = module.create_engine(handler=handler)
                configured = engine.health()
                self.assertEqual(configured["status"], "READY")
                self.assertIs(configured["live_connection_verified"], False)
                self.assertEqual(configured["product_id"], row["product_id"])
                if engine.capabilities:
                    capability = engine.capabilities[0]
                    result = module.execute(
                        capability,
                        {"offline_contract_test": True},
                        handler=handler,
                    )
                    self.assertEqual(result["accepted"], capability)
                    self.assertEqual(result["payload"], {"offline_contract_test": True})
                    self.assertEqual(len(calls), 1)
                with self.assertRaisesRegex(ValueError, "UNSUPPORTED_GOOGLE_PRODUCT_CAPABILITY"):
                    module.execute("UNDECLARED_CAPABILITY_FOR_TEST", {}, handler=handler)

    def test_all_132_adapters_are_explicitly_not_live_configured(self):
        health = health_all()
        self.assertEqual(len(health), 132)
        self.assertTrue(all(row["status"] == "NOT_CONFIGURED" for row in health))
        self.assertTrue(all(row["live_connection_verified"] is False for row in health))

    def test_product_adapter_exposes_only_matrix_capabilities(self):
        adapter = get_documented_product_adapter("google_chat")
        self.assertIn("CREATE_AND_MANAGE_MESSAGES", adapter.capabilities)
        with self.assertRaisesRegex(RuntimeError, "HANDLER_NOT_CONFIGURED"):
            adapter.execute("CREATE_AND_MANAGE_MESSAGES", {})

    def test_injected_handler_cannot_run_undeclared_capability(self):
        adapter = get_documented_product_adapter("google_chat", lambda operation, payload: True)
        with self.assertRaisesRegex(ValueError, "UNSUPPORTED_GOOGLE_PRODUCT_CAPABILITY"):
            adapter.execute("DELETE_ALL_GOOGLE_DATA", {})

    def test_unknown_product_is_rejected(self):
        with self.assertRaisesRegex(KeyError, "NOT_A_DOCUMENTATION_ONLY_GOOGLE_PRODUCT"):
            get_documented_product_adapter("gmail")


if __name__ == "__main__":
    unittest.main()
