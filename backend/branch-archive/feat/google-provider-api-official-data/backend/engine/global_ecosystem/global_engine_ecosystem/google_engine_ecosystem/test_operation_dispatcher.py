"""Input validation and dispatch contract tests for OperationDispatcher."""
import unittest

from .dispatch.operation_dispatcher import OperationDispatcher


class OperationDispatcherTests(unittest.TestCase):
    def test_bind_and_dispatch_normalize_operation_name(self):
        dispatcher = OperationDispatcher()
        dispatcher.bind("  echo  ", lambda payload: payload)
        self.assertEqual(dispatcher.dispatch(" echo ", {"ok": True}), {"ok": True})

    def test_rejects_non_string_and_empty_operation_names(self):
        dispatcher = OperationDispatcher()
        with self.assertRaisesRegex(TypeError, "NAME_MUST_BE_STRING"):
            dispatcher.bind(1, lambda payload: payload)
        with self.assertRaisesRegex(ValueError, "NAME_REQUIRED"):
            dispatcher.bind("  ", lambda payload: payload)
        with self.assertRaisesRegex(ValueError, "VALID_ENGINE_OPERATION_REQUIRED"):
            dispatcher.dispatch("  ")

    def test_rejects_non_callable_handlers(self):
        dispatcher = OperationDispatcher()
        with self.assertRaisesRegex(TypeError, "HANDLER_MUST_BE_CALLABLE"):
            dispatcher.bind("echo", None)

    def test_rejects_duplicate_bindings_after_normalization(self):
        dispatcher = OperationDispatcher()
        dispatcher.bind("echo", lambda payload: payload)
        with self.assertRaisesRegex(ValueError, "DUPLICATE_ENGINE_OPERATION"):
            dispatcher.bind(" echo ", lambda payload: payload)

    def test_rejects_non_dictionary_payload(self):
        dispatcher = OperationDispatcher()
        dispatcher.bind("echo", lambda payload: payload)
        with self.assertRaisesRegex(TypeError, "PAYLOAD_MUST_BE_A_DICTIONARY"):
            dispatcher.dispatch("echo", "invalid")

    def test_unknown_operation_has_stable_error(self):
        dispatcher = OperationDispatcher()
        with self.assertRaisesRegex(KeyError, "ENGINE_OPERATION_NOT_FOUND: missing"):
            dispatcher.dispatch("missing")


if __name__ == "__main__":
    unittest.main()
