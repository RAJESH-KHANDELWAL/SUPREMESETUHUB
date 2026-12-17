"""Independent manager for adult-relationships domain execution."""
from __future__ import annotations
from typing import Any, Callable
from .catalog import list_engines, CHILD_ECOSYSTEMS
from .registry import EngineRegistry

class EcosystemEngineManager:
    def __init__(self) -> None:
        self.registry = EngineRegistry()
        self.catalog = list_engines()
        self._handlers: dict[str, Callable[[str, dict[str, Any]], Any]] = {}

    def register(self, key: str, handler: Callable[[str, dict[str, Any]], Any]) -> Any:
        if key not in CHILD_ECOSYSTEMS:
            raise KeyError(f"UNKNOWN_ADULT_RELATIONSHIPS_ENGINE:{key}")
        registered = self.registry.register(key, handler)
        self._handlers[key] = handler
        return registered

    def get(self, key: str) -> Any:
        return self.registry.get(key)

    def execute(self, key: str, operation: str, payload: dict[str, Any] | None = None) -> Any:
        handler = self._handlers.get(key)
        if handler is None:
            raise NotImplementedError(f"ENGINE_HANDLER_NOT_CONFIGURED:{key}")
        if not str(operation).strip():
            raise ValueError("ENGINE_OPERATION_REQUIRED")
        return handler(str(operation).strip(), dict(payload or {}))

    def status(self) -> dict[str, Any]:
        return {
            "layer": "ENGINE",
            "ecosystem": "GLOBAL_ADULT_RELATIONSHIPS",
            "catalog_count": len(self.catalog),
            "registered_count": self.registry.count(),
            "configured_engine_count": len(self._handlers),
            "live_connection_verified": False,
            "status": "READY" if not self._handlers else "PARTIALLY_CONFIGURED",
        }
