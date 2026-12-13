"""Read-only STORAGE view of the dedicated Google Provider STORAGE register."""
from __future__ import annotations
from typing import Any
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.google_provider_storage_ecosystem.manager import get_official_sources

DOMAIN = "storage"
DOMAIN_LABEL = "STORAGE"
SCOPE = "Google-owned official storage documentation and API references only."

def get_status() -> dict[str, Any]:
    sources = get_official_sources()
    return {
        "provider": "Google", "domain": DOMAIN, "domain_label": DOMAIN_LABEL,
        "scope": SCOPE, "official_source_count": len(sources),
        "official_sources": sources, "classification_is_repository_defined": True,
        "global_google_product_total": None, "live_sync_performed": False,
        "repository_or_ci_data_included": False, "read_only": True,
    }

def get_manager():
    return get_status()
