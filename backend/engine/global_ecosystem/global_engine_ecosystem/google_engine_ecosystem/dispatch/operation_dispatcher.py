"""Operation dispatcher for Google ENGINE handlers."""
from collections.abc import Callable
from typing import Any

class OperationDispatcher:
    def __init__(self) -> None:
        self._handlers: dict[str, Callable[[dict[str, Any]], Any]] = {}

    def bind(self, operation: str, handler: Callable[[dict[str, Any]], Any]) -> None:
        key = operation.strip()
        if not key or key in self._handlers or not callable(handler):
            raise ValueError("INVALID_OR_DUPLICATE_ENGINE_OPERATION")
        self._handlers[key] = handler

    def dispatch(self, operation: str, payload: dict[str, Any]) -> Any:
        try:
            handler = self._handlers[operation]
        except KeyError as exc:
            raise KeyError(f"ENGINE_OPERATION_NOT_FOUND: {operation}") from exc
        return handler(dict(payload))
