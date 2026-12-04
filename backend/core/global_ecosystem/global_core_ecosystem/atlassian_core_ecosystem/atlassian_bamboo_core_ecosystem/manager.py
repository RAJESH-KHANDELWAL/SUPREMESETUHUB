"""Bamboo Core product-family metadata manager; no API transport."""
from __future__ import annotations

PRODUCT = {
    "provider": "atlassian",
    "product_id": "bamboo",
    "product_name": "Bamboo",
    "layer": "CORE",
    "core_path": "backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_bamboo_core_ecosystem",
    "live_connection_verified": False,
}

class AtlassianBambooCoreManager:
    def get_product(self):
        return dict(PRODUCT)
    def status(self):
        return {"success": True, **self.get_product()}
    def capabilities(self):
        return {"success": True, "product_id": PRODUCT["product_id"],
                "declared": [], "note": "Catalog metadata only; no remote capability is enabled."}

def get_manager():
    return AtlassianBambooCoreManager()

__all__ = ["AtlassianBambooCoreManager", "get_manager", "PRODUCT"]
