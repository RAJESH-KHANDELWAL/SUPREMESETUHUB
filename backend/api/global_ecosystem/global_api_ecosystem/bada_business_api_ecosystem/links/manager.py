"""Read-only API facade for the canonical Bada Business links catalogue."""
from __future__ import annotations

from typing import Any
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.links.manager import (
    BadaBusinessLinksCoreManager,
)


API = {
    "provider": "bada_business",
    "module": "bada_business_api_links",
    "api_folder": "bada_business_api_ecosystem/links",
    "official_api_name": None,
    "api_status": "NOT_VERIFIED",
    "official_documentation_url": None,
    "live_connection_verified": False,
}


class BadaBusinessLinksAPIManager:
    """Expose CORE catalogue data without inventing provider API endpoints."""

    def __init__(self, core: BadaBusinessLinksCoreManager | None = None) -> None:
        self.core = core or BadaBusinessLinksCoreManager()

    def get_api(self) -> dict[str, Any]:
        return dict(API)

    def list_links(self) -> dict[str, Any]:
        # This is an internal CORE catalogue read, not a remote provider API call.
        return self.core.list_links()

    def extract_referral_code(self, url: str) -> dict[str, Any]:
        return self.core.extract_referral_code(url)

    def status(self) -> dict[str, Any]:
        catalogue = self.list_links()
        return {
            "success": bool(catalogue.get("success")),
            **self.get_api(),
            "link_count": catalogue.get("count", 0),
            "api_calls_performed": 0,
        }

    def is_implementable(self) -> bool:
        return API["api_status"] == "VERIFIED_OFFICIAL_API"


def get_manager() -> BadaBusinessLinksAPIManager:
    return BadaBusinessLinksAPIManager()


__all__ = ["BadaBusinessLinksAPIManager", "get_manager", "API"]
