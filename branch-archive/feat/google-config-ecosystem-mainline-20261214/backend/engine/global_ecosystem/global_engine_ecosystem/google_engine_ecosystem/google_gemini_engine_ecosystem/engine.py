"""Provider execution boundary for GOOGLE GEMINI; no API/CORE dependency."""
from __future__ import annotations

from typing import Any, Callable


Handler = Callable[[str, dict[str, Any]], Any]


class ProviderEngine:
    """Injectable Gemini execution boundary with explicit readiness semantics."""

    provider = "GOOGLE GEMINI"
    provider_id = "google_gemini"
    layer = "ENGINE"
    supported_operations = ("generate",)

    def __init__(self, handler: Handler | None = None) -> None:
        self._handler = handler

    def health(self) -> dict[str, Any]:
        configured = callable(self._handler)
        return {
            "provider": self.provider,
            "provider_id": self.provider_id,
            "layer": self.layer,
            "supported_operations": list(self.supported_operations),
            "handler_configured": configured,
            "execution_enabled": configured,
            "status": "READY" if configured else "NOT_CONFIGURED",
            "live_connection_verified": False,
        }

    def execute(
        self, operation: str, payload: dict[str, Any] | None = None
    ) -> Any:
        normalized_operation = str(operation).strip().lower()
        if normalized_operation not in self.supported_operations:
            raise ValueError("GOOGLE_GEMINI_OPERATION_NOT_SUPPORTED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("GOOGLE_GEMINI_PAYLOAD_MUST_BE_OBJECT")
        if not callable(self._handler):
            raise NotImplementedError("GOOGLE_GEMINI_ENGINE_HANDLER_NOT_CONFIGURED")
        return self._handler(normalized_operation, dict(payload or {}))
