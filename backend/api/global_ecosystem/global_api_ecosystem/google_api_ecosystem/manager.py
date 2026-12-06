"""Provider-level manager for Google's API product mirror and family registry."""
from __future__ import annotations
from typing import Any
from .google_api_ecosystem import GOOGLE_API_ECOSYSTEM, list_google_api_ecosystems, list_google_api_groups
from .product_catalog import GOOGLE_API_PRODUCTS

class GoogleAPIEcosystemManager:
    NAME = "GOOGLE API ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem"
    def hierarchy(self) -> dict[str, Any]:
        return {"provider": self.PROVIDER, "provider_api_work": "Google APIs, developer interfaces and integration services", "api_ecosystem": self.NAME, "api_path": self.ROOT_PATH, "service_groups": list_google_api_groups()["groups"]}
    def status(self) -> dict[str, Any]:
        catalog = GOOGLE_API_ECOSYSTEM
        return {"success": True, "provider": self.PROVIDER, "layer": "API", "name": self.NAME, "ecosystem": self.NAME, "status": catalog["status"], "root_path": self.ROOT_PATH, "api_count": len(GOOGLE_API_PRODUCTS), "product_count": len(GOOGLE_API_PRODUCTS), "api_family_count": len(catalog["children"]), "adapter_family_count": len(catalog["children"]), "live_connection_verified": False, "api_calls_performed": 0, "remote_requests_performed": 0}
    def list_groups(self) -> dict[str, Any]:
        return list_google_api_groups()
    def list_apis(self) -> dict[str, Any]:
        return list_google_api_ecosystems()
    def list_products(self) -> dict[str, Any]:
        return {"success": True, "count": len(GOOGLE_API_PRODUCTS), "products": [dict(x) for x in GOOGLE_API_PRODUCTS]}
    def get_product(self, product_id: str) -> dict[str, Any] | None:
        needle = product_id.strip().casefold()
        if not needle:
            return None
        for item in GOOGLE_API_PRODUCTS:
            if item["product_id"].casefold() == needle or item["api_folder"].casefold() == needle:
                return dict(item)
        return None
    def get_api(self, api_id: str) -> dict[str, Any] | None:
        needle = api_id.strip().casefold()
        if not needle:
            return None
        for item in GOOGLE_API_ECOSYSTEM["children"]:
            if str(item.get("id", "")).casefold() == needle or str(item.get("folder", "")).casefold() == needle:
                return dict(item)
        return None
    def official_catalog(self) -> dict[str, Any]:
        from .official_catalog.manager import GoogleOfficialAPICatalogManager
        return GoogleOfficialAPICatalogManager().status()

def get_manager() -> GoogleAPIEcosystemManager:
    return GoogleAPIEcosystemManager()

__all__ = ["GoogleAPIEcosystemManager", "get_manager"]
