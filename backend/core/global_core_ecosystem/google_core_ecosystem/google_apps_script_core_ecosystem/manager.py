"""Product-level Google Core manager; catalog metadata only."""
from __future__ import annotations
import json

PRODUCT = json.loads("{\"provider\":\"google\",\"product_id\":\"google_apps_script\",\"product_name\":\"Google Apps Script\",\"category\":\"AUTOMATION_AND_DEVELOPER_TOOLS\",\"core_folder\":\"google_apps_script_core_ecosystem\",\"api_folder\":\"google_apps_script_api_ecosystem\",\"registration_status\":\"CATALOG_REGISTERED\",\"live_connection_verified\":false}")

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
