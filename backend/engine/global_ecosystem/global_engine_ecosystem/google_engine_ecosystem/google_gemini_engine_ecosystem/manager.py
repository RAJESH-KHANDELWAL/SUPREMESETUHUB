"""Lifecycle manager for the Google Gemini ENGINE namespace."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .engine import Handler, ProviderEngine

ROOT = Path(__file__).resolve().parent


class GoogleProductEngineManager:
    def __init__(self, handler: Handler | None = None) -> None:
        self.engine = ProviderEngine(handler=handler)

    def status(self) -> dict[str, Any]:
        return {
            "provider": "Google",
            "product": "Google Gemini",
            "layer": "ENGINE",
            "engine_module_present": (ROOT / "engine.py").is_file(),
            "remote_workloads_executed": 0,
            **self.engine.health(),
        }

    def execute(
        self, operation: str, payload: dict[str, Any] | None = None
    ) -> Any:
        return self.engine.execute(operation, payload)


def get_manager(handler: Handler | None = None) -> GoogleProductEngineManager:
    return GoogleProductEngineManager(handler=handler)
