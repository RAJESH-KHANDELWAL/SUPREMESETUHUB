"""Root manager for Google's provider-level ecosystem catalog."""
from __future__ import annotations
from typing import Any

from .catalog import GOOGLE_PRODUCT_ECOSYSTEMS
from .official_inventory import get_official_inventory


class GoogleEcosystemManager:
    NAME = "GOOGLE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/global_ecosystem/google_ecosystem"

    def status(self) -> dict[str, Any]:
        inventory = get_official_inventory()
        return {
            "success": True,
            "provider": self.PROVIDER,
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "existing_product_namespace_count": len(GOOGLE_PRODUCT_ECOSYSTEMS),
            "official_source_count": len(inventory["sources"]),
            "official_global_total": inventory["single_official_global_total"],
            "catalogs": inventory["sources"],
            "official_source_sync_available": True,
            "official_source_sync_module": "official_source_sync.py",
            "live_google_api_discovery_fetched": False,
            "live_google_product_catalog_fetched": False,
        }

    def official_inventory(self) -> dict[str, Any]:
        return get_official_inventory()

    def sync_official_sources(self) -> dict[str, Any]:
        """Explicitly fetch Google's official public catalogs and save snapshots."""
        from .official_source_sync import sync_all
        return sync_all()

    def list_product_namespaces(self) -> list[str]:
        return list(GOOGLE_PRODUCT_ECOSYSTEMS)


def get_manager() -> GoogleEcosystemManager:
    return GoogleEcosystemManager()


__all__ = ["GoogleEcosystemManager", "get_manager"]
