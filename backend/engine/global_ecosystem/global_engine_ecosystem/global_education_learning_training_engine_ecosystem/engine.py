"""Injectable execution boundary for GLOBAL EDUCATION LEARNING TRAINING; no API/CORE transport imports."""
from __future__ import annotations
from typing import Any
from .manager import EcosystemEngineManager

class DomainEngine:
    def __init__(self, manager: EcosystemEngineManager | None = None) -> None:
        self.manager = manager or EcosystemEngineManager()

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        action = str(operation).strip().upper()
        data = dict(payload or {})
        if action == "STATUS":
            return self.manager.status()
        if action == "EXECUTE":
            provider = str(data.pop("provider_id", "")).strip()
            provider_operation = str(data.pop("operation", "")).strip()
            result = self.manager.execute(provider, provider_operation, data)
            return {"success": True, "provider_id": provider, "result": result}
        raise ValueError(f"UNSUPPORTED_GLOBAL_EDUCATION_LEARNING_TRAINING_OPERATION:{operation}")

def create_engine() -> DomainEngine:
    return DomainEngine()
