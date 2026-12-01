"""Product-level Bada Business API manager; API contract is not yet verified."""
from __future__ import annotations

from typing import Any

from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.bada_business_core_ecosystem.manager import (
    get_manager as get_core_manager,
)

API = {
    "provider": "bada_business",
    "product_id": "bada_business",
    "product_name": "Bada Business",
    "api_folder": "bada_business_api_ecosystem",
    "official_api_name": None,
    "api_status": "NOT_VERIFIED",
    "official_documentation_url": None,
    "verification_note": "Do not infer a public API from website links. Verify an official provider API specification before adding endpoints, authentication, scopes, or methods.",
    "live_connection_verified": False,
}


class BadaBusinessProductAPIManager:
    """API facade that reports verification state and delegates catalogue reads."""

    def get_api(self) -> dict[str, Any]:
        return dict(API)

    def status(self) -> dict[str, Any]:
        core_status = get_core_manager().status()
        return {
            "success": True,
            **self.get_api(),
            "core_catalog_status": core_status.get("catalog_status"),
            "link_count": core_status.get("link_count", 0),
            "api_calls_performed": 0,
        }

    def is_implementable(self) -> bool:
        return API["api_status"] == "VERIFIED_OFFICIAL_API"


def get_manager() -> BadaBusinessProductAPIManager:
    return BadaBusinessProductAPIManager()


__all__ = ["BadaBusinessProductAPIManager", "get_manager", "API"]
