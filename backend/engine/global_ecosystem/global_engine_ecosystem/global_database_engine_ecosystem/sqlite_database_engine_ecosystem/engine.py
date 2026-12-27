"""Provider execution boundary for SQLITE DATABASE; no API/CORE dependency."""
from typing import Any


class ProviderEngine:
    provider = "SQLITE DATABASE"
    layer = "ENGINE"

    def __init__(self, handler=None):
        self._handler = handler

    def health(self):
        configured = callable(self._handler)
        return {
            "provider": self.provider,
            "layer": self.layer,
            "status": "CONFIGURED" if configured else "NOT_CONFIGURED",
            "handler_configured": configured,
            "health_check_performed": False,
            "operational_ready": False,
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None):
        if not callable(self._handler):
            raise NotImplementedError(
                self.provider + " engine handler is not configured"
            )
        return self._handler(operation, dict(payload or {}))
