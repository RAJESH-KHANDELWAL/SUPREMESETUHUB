"""Provider-level manager for Google's Engine ecosystem.

The manager exposes local execution metadata and dispatch boundaries only.
It does not imply a live Google connection or execute remote workloads.
"""
from __future__ import annotations

from typing import Any

from .catalog import CHILD_ECOSYSTEMS, list_engines
from .registry import EngineRegistry


class GoogleEngineEcosystemManager:
    NAME = "GOOGLE ENGINE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem"

    def __init__(self) -> None:
        self.registry = EngineRegistry()
        self.catalog = list_engines()

    def register(self, key: str, value: Any) -> Any:
        return self.registry.register(key, value)

    def get(self, key: str) -> Any:
        return self.registry.get(key)

    def list_child_ecosystems(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "count": len(CHILD_ECOSYSTEMS),
            "children": list(CHILD_ECOSYSTEMS),
        }

    def prepare_official_catalog(self, products: list[dict[str, Any]], apis: list[dict[str, Any]]) -> Any:
        from .official_catalog.manager import GoogleOfficialCatalogEngine
        return GoogleOfficialCatalogEngine().prepare_batch(products, apis)

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": "ENGINE",
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "status": "LOCAL_METADATA_AND_DISPATCH_BOUNDARY",
            "engine_descriptor_count": len(self.catalog),
            "child_ecosystem_count": len(CHILD_ECOSYSTEMS),
            "registered_runtime_item_count": self.registry.count(),
            "live_connection_verified": False,
            "remote_workloads_executed": 0,
        }


# Backward-compatible name retained for existing imports.
EcosystemEngineManager = GoogleEngineEcosystemManager


def get_manager() -> GoogleEngineEcosystemManager:
    return GoogleEngineEcosystemManager()


__all__ = ["GoogleEngineEcosystemManager", "EcosystemEngineManager", "get_manager"]
