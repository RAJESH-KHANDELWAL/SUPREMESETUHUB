"""Product-level Bada Business API manager; official API remains unverified."""
from __future__ import annotations
from typing import Any
from .links.manager import BadaBusinessLinksAPIManager as BadaBusinessLinksAPIManager
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.manager import BadaBusinessProductCoreManager

API = {
    "provider": "bada_business", "product_id": "bada_business",
    "product_name": "Bada Business", "api_folder": "bada_business_api_ecosystem",
    "official_api_name": None, "api_status": "NOT_VERIFIED",
    "official_documentation_url": None,
    "verification_note": "Verify an official provider API specification before adding endpoints, authentication, scopes, or methods.",
    "live_connection_verified": False,
}

class BadaBusinessProductAPIManager:
    """Read-only API capability and verification-state facade."""
    def __init__(self, core: BadaBusinessProductCoreManager | None = None) -> None:
        self.core = core or BadaBusinessProductCoreManager()
    def get_api(self) -> dict[str, Any]:
        return dict(API)
    def status(self) -> dict[str, Any]:
        core_status = self.core.status()
        return {"success": True, **self.get_api(),
                "core_catalog_status": core_status.get("catalog_status"),
                "link_count": core_status.get("link_count", 0),
                "api_calls_performed": 0}
    def is_implementable(self) -> bool:
        return API["api_status"] == "VERIFIED_OFFICIAL_API"

def get_manager() -> BadaBusinessProductAPIManager:
    return BadaBusinessProductAPIManager()

__all__ = ["BadaBusinessProductAPIManager", "BadaBusinessLinksAPIManager", "get_manager", "API"]
