"""Read-only STORAGE view of the canonical Google official source registry."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DOMAIN = "storage"
DOMAIN_LABEL = "STORAGE"
SCOPE = "Google official storage, object/file/block storage and data-retention references where source evidence supports storage capability. Do not classify every Google service as storage."


def _package_dir() -> Path:
    return Path(__file__).resolve().parent


def _canonical_registry_path() -> Path:
    for ancestor in Path(__file__).resolve().parents:
        candidate = ancestor / "global_ecosystem" / "google_ecosystem" / "official_source_registry.json"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("Canonical Google official source registry not found")


def _scope_source_ids() -> list[str]:
    scope_path = _package_dir() / "catalog_scope.json"
    scope = json.loads(scope_path.read_text(encoding="utf-8"))
    source_ids = scope.get("official_source_ids")
    if (
        not isinstance(source_ids, list)
        or not source_ids
        or any(not isinstance(source_id, str) or not source_id.strip() for source_id in source_ids)
        or len(set(source_ids)) != len(source_ids)
    ):
        raise ValueError("INVALID_STORAGE_OFFICIAL_SOURCE_SCOPE")
    return source_ids


def get_official_sources() -> list[dict[str, Any]]:
    registry = json.loads(_canonical_registry_path().read_text(encoding="utf-8"))
    all_sources = registry.get("sources")
    if not isinstance(all_sources, list):
        raise ValueError("INVALID_CANONICAL_GOOGLE_SOURCE_REGISTRY")
    source_ids = _scope_source_ids()
    by_id = {
        source.get("id"): source
        for source in all_sources
        if isinstance(source, dict) and isinstance(source.get("id"), str)
    }
    missing = [source_id for source_id in source_ids if source_id not in by_id]
    if missing:
        raise ValueError("STORAGE_OFFICIAL_SOURCE_IDS_MISSING: " + ", ".join(missing))
    return [by_id[source_id] for source_id in source_ids]


def get_status() -> dict[str, Any]:
    sources = get_official_sources()
    return {
        "provider": "Google",
        "domain": DOMAIN,
        "domain_label": DOMAIN_LABEL,
        "scope": SCOPE,
        "source_registry_scope": "STORAGE_CURATED_SOURCE_VIEW",
        "official_source_count": len(sources),
        "official_sources": sources,
        "classification_is_repository_defined": True,
        "global_google_product_total": None,
        "live_sync_performed": False,
        "read_only": True,
    }


def get_manager():
    return get_status()
