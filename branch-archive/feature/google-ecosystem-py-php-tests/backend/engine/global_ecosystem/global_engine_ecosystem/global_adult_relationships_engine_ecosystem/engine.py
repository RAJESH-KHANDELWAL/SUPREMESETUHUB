"""Top-level execution boundary for adult-relationships domains."""
from __future__ import annotations
from typing import Any
from .manager import EcosystemEngineManager

class AdultRelationshipsEngine:
    def __init__(self, manager: EcosystemEngineManager | None = None) -> None:
        self.manager = manager or EcosystemEngineManager()

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        action = str(operation).strip().upper()
        data = dict(payload or {})
        if action == "STATUS":
            return self.manager.status()
        if action == "EXECUTE":
            child = str(data.pop("engine_id", "")).strip()
            child_operation = str(data.pop("operation", "")).strip()
            result = self.manager.execute(child, child_operation, data)
            return {"success": True, "engine_id": child, "result": result}
        raise ValueError(f"UNSUPPORTED_ADULT_RELATIONSHIPS_OPERATION:{operation}")

def create_engine() -> AdultRelationshipsEngine:
    return AdultRelationshipsEngine()
