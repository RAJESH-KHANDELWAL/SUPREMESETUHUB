"""Lifecycle manager for the independent Google Gemini ENGINE."""
from __future__ import annotations

from typing import Any

from .catalog import PROVIDER
from .engine import GoogleGeminiEngine, Handler
from .registry import GoogleGeminiRegistry


class GoogleGeminiEngineManager:
    def __init__(self, handler: Handler | None = None) -> None:
        self.registry = GoogleGeminiRegistry()
        self.engine = self.registry.register(
            PROVIDER["adapter_provider_id"], GoogleGeminiEngine(handler=handler)
        )

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "provider": PROVIDER["provider_name"],
            "layer": "ENGINE",
            "registered_count": self.registry.count(),
            **self.engine.health(),
        }

    def execute(
        self, operation: str, payload: dict[str, Any] | None = None
    ) -> Any:
        return self.engine.execute(operation, payload)


def get_manager(handler: Handler | None = None) -> GoogleGeminiEngineManager:
    return GoogleGeminiEngineManager(handler=handler)
