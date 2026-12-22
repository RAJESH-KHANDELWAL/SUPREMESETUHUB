"""Handler-injected RoomPlan execution boundary; no cloud API is implied."""
from __future__ import annotations
from typing import Any, Callable

class AppleRoomPlanEngine:
    provider = "APPLE"
    ecosystem_id = "apple_roomplan"

    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None) -> None:
        self._handler = handler

    def status(self) -> dict[str, Any]:
        return {"layer": "ENGINE", "provider": self.provider, "ecosystem_id": self.ecosystem_id,
                "status": "READY" if callable(self._handler) else "NOT_CONFIGURED",
                "live_connection_verified": False}

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        if not callable(self._handler):
            raise NotImplementedError("APPLE_ROOMPLAN_HANDLER_NOT_CONFIGURED")
        operation = str(operation).strip()
        if not operation:
            raise ValueError("ENGINE_OPERATION_REQUIRED")
        return self._handler(operation, dict(payload or {}))

def create_engine(handler=None) -> AppleRoomPlanEngine:
    return AppleRoomPlanEngine(handler)
