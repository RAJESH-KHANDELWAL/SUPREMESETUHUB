"""Independent cultural knowledge engine over the global domain catalogue."""
from __future__ import annotations

from typing import Any, Callable

from backend.global_ecosystem.global_vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_ecosystem import (
    CULTURAL_DOMAINS,
    search_knowledge,
)
from .discovery import normalize_query


class GlobalCulturalEngine:
    """Discover and search cultural domains without depending on the CORE layer."""

    def __init__(
        self,
        domain_catalog: dict[str, Any] | None = None,
        foundation_search: Callable[[str], list[dict[str, Any]]] | None = None,
    ) -> None:
        self._domain_catalog = domain_catalog if domain_catalog is not None else CULTURAL_DOMAINS
        self._foundation_search = foundation_search or search_knowledge

    def _domains(self) -> list[dict[str, Any]]:
        return [
            {"id": domain_id, "name": domain_id.replace("_", " ").title()}
            for domain_id in self._domain_catalog
        ]

    def search(self, query: str, domain: str | None = None) -> dict[str, Any]:
        needle = normalize_query(query)
        if not needle:
            raise ValueError("CULTURAL_SEARCH_QUERY_REQUIRED")
        domains = self._domains()
        known = {item["id"] for item in domains}
        if domain and domain not in known:
            raise KeyError(f"CULTURAL_DOMAIN_NOT_FOUND:{domain}")
        selected = [item for item in domains if domain is None or item["id"] == domain]
        matches = []
        for item in selected:
            package = self._domain_catalog[item["id"]]
            search_fn = getattr(package, "search_knowledge", None)
            if callable(search_fn):
                for record in search_fn(needle):
                    matches.append({"domain": item["id"], "record": record})
            else:
                records = getattr(package, "KNOWLEDGE_RECORDS", ())
                for record in records:
                    text = " ".join(str(value) for value in record.values()) if isinstance(record, dict) else str(record)
                    if needle.casefold() in text.casefold():
                        matches.append({"domain": item["id"], "record": record})
        return {
            "query": needle,
            "domains_searched": [item["id"] for item in selected],
            "domain_matches": matches,
            "foundational_matches": self._foundation_search(needle),
            "content_status": "MATCHES_FOUND" if matches else "PARTIAL_CORPUS_NO_DOMAIN_MATCH",
        }

    def status(self) -> dict[str, Any]:
        return {
            "name": "GLOBAL_CULTURAL_KNOWLEDGE_ENGINE",
            "status": "READY",
            "registered_domain_count": len(self._domains()),
            "capabilities": ["DOMAIN_DISCOVERY", "FOUNDATIONAL_SEARCH", "EVIDENCE_AWARE_ROUTING"],
            "corpus_status": "IN_PROGRESS",
        }
