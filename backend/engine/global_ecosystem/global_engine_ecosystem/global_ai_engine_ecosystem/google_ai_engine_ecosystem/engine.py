"""Google Gemini execution boundary owned exclusively by the ENGINE layer.

This boundary is intentionally injectable. Runtime transport is supplied by the
registered google_gemini adapter; package presence alone never claims connectivity.
"""
from __future__ import annotations

from typing import Any, Callable


class ProviderEngine:
    """Provider-scoped execution boundary with no API or CORE imports."""

    LAYER = "ENGINE"
    PROVIDER_ID = "google"
    ADAPTER_PROVIDER_ID = "google_gemini"
    CAPABILITIES = ("text", "chat")

    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None):
        self._handler = handler

    def health(self) -> dict[str, Any]:
        configured = callable(self._handler)
        return {
            "provider_id": self.PROVIDER_ID,
            "adapter_provider_id": self.ADAPTER_PROVIDER_ID,
            "layer": self.LAYER,
            "capabilities": list(self.CAPABILITIES),
            "status": "READY" if configured else "NOT_CONFIGURED",
            "live_verified": False,
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        if operation != "generate":
            raise ValueError("GOOGLE_GEMINI_OPERATION_NOT_SUPPORTED")
        if not isinstance(payload, (dict, type(None))):
            raise ValueError("GOOGLE_GEMINI_PAYLOAD_MUST_BE_OBJECT")
        if not callable(self._handler):
            raise NotImplementedError("GOOGLE_GEMINI_ENGINE_HANDLER_NOT_CONFIGURED")
        return self._handler(operation, dict(payload or {}))
