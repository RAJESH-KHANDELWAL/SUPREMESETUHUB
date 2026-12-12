"""Read-only status service for the Google ENGINE ecosystem."""
from __future__ import annotations

from typing import Any


class EcosystemService:
    def __init__(self, registry: Any) -> None:
        if registry is None or not callable(getattr(registry, "list_entries", None)):
            raise TypeError("ENGINE_REGISTRY_MUST_EXPOSE_LIST_ENTRIES")
        self.registry = registry

    def status(self) -> dict[str, Any]:
        entries = self.registry.list_entries()
        if not isinstance(entries, (list, tuple)):
            raise TypeError("ENGINE_REGISTRY_ENTRIES_MUST_BE_A_SEQUENCE")
        return {
            "layer": "ENGINE",
            "records": len(entries),
            "mode": "offline",
            "live_access": False,
            "dispatch_enabled": False,
        }
