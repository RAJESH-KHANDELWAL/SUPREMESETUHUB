"""Provider execution boundary for GOOGLE CALENDAR; no API/CORE dependency."""
from typing import Any


class ProviderEngine:
    provider = "GOOGLE CALENDAR"
    layer = "ENGINE"

    def __init__(self, handler=None):
        if handler is not None and not callable(handler):
            raise TypeError("GOOGLE_CALENDAR_ENGINE_HANDLER_MUST_BE_CALLABLE")
        self._handler = handler

    def health(self):
        configured = callable(self._handler)
        return {
            "provider": self.provider,
            "layer": self.layer,
            "status": "ADAPTER_CONFIGURED" if configured else "NOT_CONFIGURED",
            "dispatch_enabled": configured,
            # An injected handler is not proof of OAuth or a successful live API call.
            "live_connection_verified": False,
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None):
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("GOOGLE_CALENDAR_ENGINE_OPERATION_REQUIRED")
        if payload is not None and not isinstance(payload, dict):
            raise TypeError("GOOGLE_CALENDAR_ENGINE_PAYLOAD_MUST_BE_A_DICTIONARY")
        if not callable(self._handler):
            raise RuntimeError("GOOGLE_CALENDAR_ENGINE_HANDLER_NOT_CONFIGURED")
        return self._handler(operation.strip(), dict(payload or {}))
