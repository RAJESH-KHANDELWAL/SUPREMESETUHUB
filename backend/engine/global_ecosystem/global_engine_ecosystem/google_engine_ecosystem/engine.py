"""Configurable provider execution boundary for GOOGLE ENGINE."""
from __future__ import annotations

from typing import Any, Callable


class ProviderEngine:
    """Small single-handler adapter for provider-specific execution.

    Provider credentials and HTTP/API clients must be injected by the API layer.
    An unconfigured engine is not reported as ready and cannot execute work.
    """

    provider = "GOOGLE"

    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None):
        if handler is not None and not callable(handler):
            raise TypeError("ENGINE_HANDLER_MUST_BE_CALLABLE")
        self._handler = handler

    def health(self) -> dict[str, Any]:
        configured = callable(self._handler)
        return {
            "provider": self.provider,
            "layer": "ENGINE",
            # A configured local callback enables dispatch only; it does not
            # establish an authenticated or live Google provider connection.
            "status": "HANDLER_CONFIGURED" if configured else "NOT_CONFIGURED",
            "execution_enabled": configured,
            "handler_dispatch_configured": configured,
            "live_connection_verified": False,
        }

    def execute(
        self,
        operation: str,
        payload: dict[str, Any] | None = None,
    ) -> Any:
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("VALID_ENGINE_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY")
        if not callable(self._handler):
            raise RuntimeError("GOOGLE_ENGINE_HANDLER_NOT_CONFIGURED")
        return self._handler(operation.strip(), dict(payload or {}))
