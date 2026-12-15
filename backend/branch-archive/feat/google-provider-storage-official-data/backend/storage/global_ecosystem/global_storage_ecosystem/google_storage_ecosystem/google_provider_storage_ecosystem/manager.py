"""Offline read-only registry for Google Provider STORAGE official sources."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DATA_PATH = Path(__file__).with_name("official_sources.json")
ALLOWED_HOSTS = {"cloud.google.com", "developers.google.com", "firebase.google.com"}

def _validate(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict) or data.get("provider") != "Google":
        raise ValueError("GOOGLE_PROVIDER_STORAGE_DATA_REQUIRED")
    if data.get("repository_layer") != "STORAGE":
        raise ValueError("GOOGLE_PROVIDER_STORAGE_LAYER_REQUIRED")
    if data.get("official_google_taxonomy") is not False:
        raise ValueError("REPOSITORY_CLASSIFICATION_MUST_NOT_CLAIM_GOOGLE_TAXONOMY")
    rows = data.get("sources")
    if not isinstance(rows, list) or not rows:
        raise ValueError("GOOGLE_OFFICIAL_STORAGE_SOURCES_REQUIRED")
    seen: set[str] = set()
    for index, row in enumerate(rows):
        fields = ("id", "title", "url", "source_owner", "source_type", "storage_area", "evidence_scope")
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k].strip() for k in fields):
            raise ValueError(f"INCOMPLETE_STORAGE_SOURCE:{index}")
        parsed = urlparse(row["url"])
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
            raise ValueError(f"NON_OFFICIAL_GOOGLE_STORAGE_SOURCE:{index}")
        if row["source_owner"] not in {"Google", "Google Cloud"}:
            raise ValueError(f"NON_GOOGLE_SOURCE_OWNER:{index}")
        if row["id"] in seen:
            raise ValueError(f"DUPLICATE_STORAGE_SOURCE_ID:{row['id']}")
        seen.add(row["id"])
    return data

def get_official_sources() -> list[dict[str, Any]]:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return list(_validate(data)["sources"])

def get_status() -> dict[str, Any]:
    sources = get_official_sources()
    return {
        "provider": "Google", "repository_layer": "STORAGE",
        "official_source_count": len(sources), "official_sources": sources,
        "official_google_taxonomy": False,
        "repository_or_ci_data_included": False,
        "network_access_performed": False,
        "live_storage_connection_verified": False,
        "storage_operations_enabled": False,
        "read_only": True,
    }
