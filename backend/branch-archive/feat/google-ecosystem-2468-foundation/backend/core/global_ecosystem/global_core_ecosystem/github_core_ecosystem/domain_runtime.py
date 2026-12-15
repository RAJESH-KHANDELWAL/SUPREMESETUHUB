"""Read-only domain manager for GitHub Core."""
from __future__ import annotations
from typing import Any
from .domain_catalog import DOMAIN_DEFINITIONS, github_domain_summary, list_github_domain_inventory

class GitHubCoreDomainManager:
    DOMAIN_ID = ""
    def __init__(self, domain_id: str | None = None) -> None:
        if domain_id is not None:
            self.DOMAIN_ID = str(domain_id).strip().upper()
        if self.DOMAIN_ID not in DOMAIN_DEFINITIONS:
            raise ValueError(f"UNKNOWN_GITHUB_CORE_DOMAIN: {self.DOMAIN_ID}")
        self._definition = DOMAIN_DEFINITIONS[self.DOMAIN_ID]

    def status(self) -> dict[str, Any]:
        item = next(x for x in github_domain_summary()["domains"] if x["domain_id"] == self.DOMAIN_ID)
        return {"success": True, "domain_id": self.DOMAIN_ID, **self._definition,
                "status": "CORE_DOMAIN_AVAILABLE", "offering_count": item["offering_count"],
                "live_connections_verified": 0, "api_calls_performed": 0}

    def list_offerings(self) -> dict[str, Any]:
        items = [x for x in list_github_domain_inventory() if x["core_domain_id"] == self.DOMAIN_ID]
        return {"success": True, "domain_id": self.DOMAIN_ID, "count": len(items), "offerings": items}

    def get_offering(self, offering_id: str) -> dict[str, Any] | None:
        needle = str(offering_id).strip().casefold()
        if not needle:
            return None
        return next((x for x in list_github_domain_inventory()
                     if x["core_domain_id"] == self.DOMAIN_ID
                     and needle in {str(x.get("family", "")).casefold(), str(x.get("ecosystem_id", "")).casefold(),
                                    str(x.get("name", "")).casefold()}), None)

__all__ = ["GitHubCoreDomainManager"]
