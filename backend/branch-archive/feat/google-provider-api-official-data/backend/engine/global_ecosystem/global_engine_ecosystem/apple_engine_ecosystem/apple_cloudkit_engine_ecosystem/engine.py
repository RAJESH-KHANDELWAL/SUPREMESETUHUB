"""Handler-injected execution boundary for Apple CloudKit."""
from __future__ import annotations
from typing import Any, Callable

class AppleCloudKitEngine:
    provider = "APPLE"
    ecosystem_id = "apple_cloudkit"

    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None) -> None:
        self._handler = handler

    def status(self) -> dict[str, Any]:
        return {"layer": "ENGINE", "provider": self.provider, "ecosystem_id": self.ecosystem_id,
                "status": "READY" if callable(self._handler) else "NOT_CONFIGURED",
                "live_connection_verified": False}

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        if not callable(self._handler):
            raise NotImplementedError("APPLE_CLOUDKIT_HANDLER_NOT_CONFIGURED")
        action = str(operation).strip()
        if not action:
            raise ValueError("ENGINE_OPERATION_REQUIRED")
        return self._handler(action, dict(payload or {}))

def create_engine(handler=None) -> AppleCloudKitEngine:
    return AppleCloudKitEngine(handler)
