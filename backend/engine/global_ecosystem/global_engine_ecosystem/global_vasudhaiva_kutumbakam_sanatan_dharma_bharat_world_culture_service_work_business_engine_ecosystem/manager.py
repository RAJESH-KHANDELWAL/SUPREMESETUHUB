"""ENGINE orchestration for culture-service-work-business discovery."""
from __future__ import annotations
from typing import Any
from .service import GlobalBadaBusinessCulturalServiceWorkBusinessEngine
from .discovery import search_catalogue

class GlobalCultureServiceWorkBusinessEngine:
    def __init__(self, core: Any | None = None) -> None:
        self.core = core if core is not None else GlobalBadaBusinessCulturalServiceWorkBusinessEngine()

    def status(self) -> dict[str, Any]:
        return {"component":"ENGINE","status":"READY","capabilities":["CATALOGUE_DISCOVERY","DOMAIN_FILTERING","RELEVANCE_RANKING"],"live_marketplace":False}

    def catalogue(self, domain: str | None = None) -> list[dict[str,Any]]:
        return self.core.catalogue(domain)

    def search(self, query: str, domain: str | None = None) -> dict[str,Any]:
        matches = search_catalogue(self.core.catalogue(), query, domain)
        return {"query":query.strip(),"domain":domain.upper() if domain else None,"count":len(matches),"results":matches,"classification_only":True,"live_providers":False,"live_jobs_or_gigs":False}
