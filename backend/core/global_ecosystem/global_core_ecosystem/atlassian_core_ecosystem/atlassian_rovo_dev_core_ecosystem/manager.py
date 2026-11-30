"""Rovo Dev Core product-family metadata manager; no API transport."""
from __future__ import annotations

PRODUCT = {
    "provider": "atlassian",
    "product_id": "rovo_dev",
    "product_name": "Rovo Dev",
    "layer": "CORE",
    "core_path": "backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_rovo_dev_core_ecosystem",
    "live_connection_verified": False,
}

class AtlassianRovoDevCoreManager:
    def get_product(self):
        return dict(PRODUCT)
    def status(self):
        return {"success": True, **self.get_product()}
    def capabilities(self):
        return {"success": True, "product_id": PRODUCT["product_id"],
                "declared": [], "note": "Catalog metadata only; no remote capability is enabled."}

def get_manager():
    return AtlassianRovoDevCoreManager()

__all__ = ["AtlassianRovoDevCoreManager", "get_manager", "PRODUCT"]
