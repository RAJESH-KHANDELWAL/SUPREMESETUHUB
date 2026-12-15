"""Canonical provider-level Atlassian API ecosystem manager."""
from __future__ import annotations
from typing import Any
from .atlassian_api_ecosystem import get_atlassian_api_ecosystem, list_atlassian_api_ecosystems

class AtlassianAPIEcosystemManager:
    NAME = "ATLASSIAN API ECOSYSTEM"
    PROVIDER = "Atlassian"
    ROOT_PATH = "backend/api/global_ecosystem/global_api_ecosystem/atlassian_api_ecosystem"

    def status(self) -> dict[str, Any]:
        catalog = get_atlassian_api_ecosystem()
        return {"success": True, "provider": self.PROVIDER, "name": self.NAME,
                "api_family_count": len(catalog["api_family_paths"]),
                "product_count": len(catalog["products"]),
                "live_connection_verified": False, "api_calls_performed": 0}

    def hierarchy(self) -> dict[str, Any]:
        return {"provider": self.PROVIDER, "provider_api_work": "Atlassian product, platform and developer APIs",
                "api_ecosystem": self.NAME, "api_path": self.ROOT_PATH}

    def list_apis(self) -> list[str]:
        return list_atlassian_api_ecosystems()

    def catalog(self) -> dict[str, Any]:
        return get_atlassian_api_ecosystem()

def get_manager() -> AtlassianAPIEcosystemManager:
    return AtlassianAPIEcosystemManager()

__all__ = ["AtlassianAPIEcosystemManager", "get_manager"]
