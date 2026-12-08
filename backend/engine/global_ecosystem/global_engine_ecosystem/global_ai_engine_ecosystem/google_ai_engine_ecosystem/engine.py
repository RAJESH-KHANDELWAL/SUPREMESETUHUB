"""Injectable Google Gemini execution boundary; no network by default."""
from __future__ import annotations

from typing import Any, Callable


Handler = Callable[[str, dict[str, Any]], Any]


class GoogleGeminiEngine:
    LAYER = "ENGINE"
    PROVIDER_ID = "google"
    ADAPTER_PROVIDER_ID = "google_gemini"
    CAPABILITIES = ("text", "chat", "generate")

    def __init__(self, handler: Handler | None = None) -> None:
        self._handler = handler

    def health(self) -> dict[str, Any]:
        configured = callable(self._handler)
        return {
            "provider_id": self.PROVIDER_ID,
            "adapter_provider_id": self.ADAPTER_PROVIDER_ID,
            "provider": "Google Gemini",
            "layer": self.LAYER,
            "capabilities": list(self.CAPABILITIES),
            "status": "READY" if configured else "NOT_CONFIGURED",
            "handler_configured": configured,
            "live_connection_verified": False,
        }

    def execute(
        self, operation: str, payload: dict[str, Any] | None = None
    ) -> Any:
        if operation != "generate":
            raise ValueError("GOOGLE_GEMINI_OPERATION_NOT_SUPPORTED")
        if payload is not None and not isinstance(payload, dict):
            raise ValueError("GOOGLE_GEMINI_PAYLOAD_MUST_BE_OBJECT")
        if not callable(self._handler):
            raise NotImplementedError("GOOGLE_GEMINI_HANDLER_NOT_CONFIGURED")
        return self._handler(operation, dict(payload or {}))
