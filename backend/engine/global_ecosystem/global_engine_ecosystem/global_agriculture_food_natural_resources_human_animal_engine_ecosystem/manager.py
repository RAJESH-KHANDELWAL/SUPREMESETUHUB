"""Independent provider orchestration for GLOBAL AGRICULTURE FOOD NATURAL RESOURCES HUMAN ANIMAL."""
from __future__ import annotations
from typing import Any, Callable
from .catalog import CHILD_ECOSYSTEMS, list_engines
from .registry import EngineRegistry

class EcosystemEngineManager:
    def __init__(self) -> None:
        self.registry = EngineRegistry()
        self.catalog = list_engines()
        self._handlers: dict[str, Callable[[str, dict[str, Any]], Any]] = {}

    def register(self, key: str, handler: Callable[[str, dict[str, Any]], Any]) -> Any:
        normalized = str(key).strip()
        if normalized not in CHILD_ECOSYSTEMS:
            raise KeyError(f"UNKNOWN_GLOBAL_AGRICULTURE_FOOD_NATURAL_RESOURCES_HUMAN_ANIMAL_ENGINE:{normalized}")
        if not callable(handler):
            raise TypeError("handler must be callable")
        registered = self.registry.register(normalized, handler)
        self._handlers[normalized] = handler
        return registered

    def execute(self, key: str, operation: str, payload: dict[str, Any] | None = None) -> Any:
        handler = self._handlers.get(str(key).strip())
        if handler is None:
            raise NotImplementedError(f"ENGINE_HANDLER_NOT_CONFIGURED:{key}")
        action = str(operation).strip()
        if not action:
            raise ValueError("ENGINE_OPERATION_REQUIRED")
        return handler(action, dict(payload or {}))

    def status(self) -> dict[str, Any]:
        return {
            "layer": "ENGINE", "ecosystem": "GLOBAL_AGRICULTURE_FOOD_NATURAL_RESOURCES_HUMAN_ANIMAL",
            "catalog_count": len(self.catalog),
            "registered_count": self.registry.count(),
            "configured_engine_count": len(self._handlers),
            "live_connections_verified": False,
            "status": "PARTIALLY_CONFIGURED" if self._handlers else "NOT_CONFIGURED",
        }
