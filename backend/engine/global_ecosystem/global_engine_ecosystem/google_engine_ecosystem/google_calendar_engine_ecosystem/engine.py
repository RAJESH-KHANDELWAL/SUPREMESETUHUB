"""Provider execution boundary for GOOGLE CALENDAR; no API/CORE dependency."""
from typing import Any


class ProviderEngine:
    provider = "GOOGLE CALENDAR"
    layer = "ENGINE"

    def __init__(self, handler=None):
        self._handler = handler

    def health(self):
        configured = callable(self._handler)
        return {
            "provider": self.provider,
            "layer": self.layer,
            "status": "ADAPTER_CONFIGURED" if configured else "NOT_CONFIGURED",
            "live_connection_verified": False,
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None):
        if not callable(self._handler):
            raise NotImplementedError(
                self.provider + " engine handler is not configured"
            )
        return self._handler(operation, dict(payload or {}))
