"""Manager for the independent Google Gemini ENGINE boundary."""
from __future__ import annotations

from typing import Any, Callable

from .engine import ProviderEngine
from .models import GoogleGeminiEngineIdentity
from .registry import GoogleGeminiEngineRegistry


class GoogleGeminiEngineManager:
    def __init__(self, handler: Callable[[str, dict[str, Any]], Any] | None = None):
        self.identity = GoogleGeminiEngineIdentity()
        self.registry = GoogleGeminiEngineRegistry()
        self.engine = self.registry.register(
            self.identity.provider_id, ProviderEngine(handler=handler)
        )

    def status(self) -> dict[str, Any]:
        return {
            "provider": "Google Gemini",
            "layer": "ENGINE",
            "registered_count": self.registry.count(),
            **self.engine.health(),
        }

    def execute(self, operation: str, payload: dict[str, Any] | None = None) -> Any:
        return self.engine.execute(operation, payload)


def get_manager(
    handler: Callable[[str, dict[str, Any]], Any] | None = None,
) -> GoogleGeminiEngineManager:
    return GoogleGeminiEngineManager(handler=handler)
