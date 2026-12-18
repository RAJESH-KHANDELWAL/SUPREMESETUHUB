"""Operation dispatcher for Google ENGINE handlers."""
from collections.abc import Callable
from typing import Any


class OperationDispatcher:
    def __init__(self) -> None:
        self._handlers: dict[str, Callable[[dict[str, Any]], Any]] = {}

    def bind(self, operation: str, handler: Callable[[dict[str, Any]], Any]) -> None:
        if not isinstance(operation, str):
            raise TypeError("ENGINE_OPERATION_NAME_MUST_BE_STRING")
        key = operation.strip()
        if not key:
            raise ValueError("ENGINE_OPERATION_NAME_REQUIRED")
        if not callable(handler):
            raise TypeError("ENGINE_OPERATION_HANDLER_MUST_BE_CALLABLE")
        if key in self._handlers:
            raise ValueError("DUPLICATE_ENGINE_OPERATION: " + key)
        self._handlers[key] = handler

    def dispatch(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("VALID_ENGINE_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY")
        key = operation.strip()
        try:
            handler = self._handlers[key]
        except KeyError as exc:
            raise KeyError(f"ENGINE_OPERATION_NOT_FOUND: {key}") from exc
        return handler(dict(payload or {}))
