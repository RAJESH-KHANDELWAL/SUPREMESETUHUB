"""Statuspage Core product-family metadata manager; no API transport."""
from __future__ import annotations

PRODUCT = {
    "provider": "atlassian",
    "product_id": "statuspage",
    "product_name": "Statuspage",
    "layer": "CORE",
    "core_path": "backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_statuspage_core_ecosystem",
    "live_connection_verified": False,
}

class AtlassianStatuspageCoreManager:
    def get_product(self):
        return dict(PRODUCT)
    def status(self):
        return {"success": True, **self.get_product()}
    def capabilities(self):
        return {"success": True, "product_id": PRODUCT["product_id"],
                "declared": [], "note": "Catalog metadata only; no remote capability is enabled."}

def get_manager():
    return AtlassianStatuspageCoreManager()

__all__ = ["AtlassianStatuspageCoreManager", "get_manager", "PRODUCT"]
