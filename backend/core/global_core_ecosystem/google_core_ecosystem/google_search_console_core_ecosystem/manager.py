"""Product-level Google Core manager; catalog metadata only."""
from __future__ import annotations
import json

PRODUCT = json.loads("{\"provider\":\"google\",\"product_id\":\"google_search_console\",\"product_name\":\"Google Search Console\",\"category\":\"SEO_AND_SEARCH_PERFORMANCE\",\"core_folder\":\"google_search_console_core_ecosystem\",\"api_folder\":\"google_search_console_api_ecosystem\",\"registration_status\":\"CATALOG_REGISTERED\",\"live_connection_verified\":false}")

class GoogleProductCoreManager:
    def get_product(self):
        return dict(PRODUCT)
    def status(self):
        return {"success": True, **self.get_product()}
    def capabilities(self):
        return {"success": True, "product_id": PRODUCT["product_id"], "declared": [], "note": "Catalog registration does not imply executable capabilities."}

def get_manager():
    return GoogleProductCoreManager()

__all__ = ["GoogleProductCoreManager", "get_manager", "PRODUCT"]
