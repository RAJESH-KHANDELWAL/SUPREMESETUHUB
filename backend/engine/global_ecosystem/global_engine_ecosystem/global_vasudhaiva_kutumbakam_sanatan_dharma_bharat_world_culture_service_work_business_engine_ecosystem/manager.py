"""ENGINE orchestration for culture-service-work-business discovery."""
from __future__ import annotations

from typing import Any

from backend.global_ecosystem.global_bada_business_ecosystem.global_vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_business_ecosystem.business_domain import (
    BUSINESS_DOMAINS,
)
from .discovery import search_catalogue


class GlobalCultureServiceWorkBusinessEngine:
    """Search the canonical business-domain taxonomy without CORE-layer coupling."""

    def status(self) -> dict[str, Any]:
        return {
            "component": "ENGINE",
            "status": "READY",
            "capabilities": ["CATALOGUE_DISCOVERY", "DOMAIN_FILTERING", "RELEVANCE_RANKING"],
            "catalogue_domain_count": len(BUSINESS_DOMAINS),
            "live_marketplace": False,
        }

    def catalogue(self, domain: str | None = None) -> list[dict[str, Any]]:
        selected = []
        normalized_domain = domain.upper() if domain else None
        for slug, definition in BUSINESS_DOMAINS.items():
            domain_id = slug.upper()
            if normalized_domain and normalized_domain not in {domain_id, slug}:
                continue
            activities = list(definition.get("activities", ()))
            selected.append({
                "id": domain_id,
                "domain": domain_id,
                "name": definition["name"],
                "description": "Repository-defined cultural service, work and business capability domain.",
                "keywords": activities,
                "work_types": activities,
                "business_types": activities,
                "classification_status": "TAXONOMY_ONLY",
            })
        return selected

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
