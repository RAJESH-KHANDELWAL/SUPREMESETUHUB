"""ENGINE orchestration for culture-service-work-business discovery.

This layer consumes an injected catalogue port. It deliberately does not
instantiate or import a CORE implementation; callers wire the appropriate
catalogue adapter at the application composition boundary.
"""
from __future__ import annotations

from typing import Any, Protocol

from .discovery import search_catalogue


class CulturalServiceWorkBusinessCataloguePort(Protocol):
    """Minimal domain contract required by this ENGINE."""

    def catalogue(self, domain: str | None = None) -> list[dict[str, Any]]: ...


class GlobalCultureServiceWorkBusinessEngine:
    def __init__(
        self,
        core: CulturalServiceWorkBusinessCataloguePort | None = None,
    ) -> None:
        # Keep the historical parameter name for caller compatibility. The
        # value is a port, not a concrete dependency on the CORE layer.
        self.core = core

    def status(self) -> dict[str, Any]:
        configured = self.core is not None
        return {
            "component": "ENGINE",
            "status": "READY" if configured else "NOT_CONFIGURED",
            "capabilities": [
                "CATALOGUE_DISCOVERY",
                "DOMAIN_FILTERING",
                "RELEVANCE_RANKING",
            ],
            "catalogue_port_configured": configured,
            "live_marketplace": False,
        }

    def catalogue(self, domain: str | None = None) -> list[dict[str, Any]]:
        if self.core is None:
            raise RuntimeError("CULTURAL_SERVICE_WORK_BUSINESS_CATALOGUE_PORT_NOT_CONFIGURED")
        return self.core.catalogue(domain)

    def search(self, query: str, domain: str | None = None) -> dict[str, Any]:
        matches = search_catalogue(self.catalogue(), query, domain)
        return {
            "query": query.strip(),
            "domain": domain.upper() if domain else None,
            "count": len(matches),
            "results": matches,
            "classification_only": True,
            "live_providers": False,
            "live_jobs_or_gigs": False,
        }
