"""Offline, read-only Google Provider ENGINE official-source registry."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

DATA_PATH = Path(__file__).with_name("official_sources.json")
SERVICES_PATH = Path(__file__).with_name("official_engine_services.json")
ALLOWED_HOSTS = {"docs.cloud.google.com", "cloud.google.com"}

def _validate_sources(data: Any) -> list[dict[str, Any]]:
    if not isinstance(data, dict) or data.get("provider") != "Google":
        raise ValueError("GOOGLE_PROVIDER_ENGINE_DATA_REQUIRED")
    if data.get("repository_layer") != "ENGINE" or data.get("official_google_taxonomy") is not False:
        raise ValueError("GOOGLE_PROVIDER_ENGINE_SCOPE_INVALID")
    rows = data.get("sources")
    if not isinstance(rows, list) or not rows:
        raise ValueError("GOOGLE_OFFICIAL_SOURCES_REQUIRED")
    seen = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"INVALID_SOURCE_RECORD:{index}")
        for key in ("id", "title", "url", "source_owner", "source_type", "engine_area", "evidence_scope"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"INCOMPLETE_SOURCE_RECORD:{index}")
        parsed = urlparse(row["url"])
        if row["source_owner"] != "Google" or parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
            raise ValueError(f"NON_OFFICIAL_GOOGLE_SOURCE_URL:{index}")
        if row["id"] in seen:
            raise ValueError(f"DUPLICATE_SOURCE_ID:{row['id']}")
        seen.add(row["id"])
    return rows

def _validate_services(data: Any) -> list[dict[str, Any]]:
    if not isinstance(data, dict) or data.get("provider") != "Google" or data.get("data_kind") != "official_public_service_reference":
        raise ValueError("GOOGLE_OFFICIAL_ENGINE_SERVICE_DATA_REQUIRED")
    rows = data.get("services")
    if not isinstance(rows, list) or not rows:
        raise ValueError("GOOGLE_OFFICIAL_ENGINE_SERVICES_REQUIRED")
    seen = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"INVALID_OFFICIAL_SERVICE_RECORD:{index}")
        for key in ("service_id", "name", "description", "official_source_url", "source_owner"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"INCOMPLETE_OFFICIAL_SERVICE_RECORD:{index}")
        parsed = urlparse(row["official_source_url"])
        if row["source_owner"] != "Google" or parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
            raise ValueError(f"NON_OFFICIAL_GOOGLE_SERVICE_SOURCE:{index}")
        if row["service_id"] in seen:
            raise ValueError(f"DUPLICATE_OFFICIAL_SERVICE_ID:{row['service_id']}")
        seen.add(row["service_id"])
    return rows

def get_official_sources() -> list[dict[str, Any]]:
    return _validate_sources(json.loads(DATA_PATH.read_text(encoding="utf-8")))

def get_official_engine_services() -> list[dict[str, Any]]:
    return _validate_services(json.loads(SERVICES_PATH.read_text(encoding="utf-8")))

def get_status() -> dict[str, Any]:
    sources = get_official_sources()
    services = get_official_engine_services()
    return {
        "provider": "Google", "repository_layer": "ENGINE",
        "official_source_count": len(sources), "official_sources": sources,
        "official_engine_service_count": len(services), "official_engine_services": services,
        "official_google_taxonomy": False, "repository_or_ci_data_included": False,
        "network_access_performed": False, "live_engine_connection_verified": False,
        "read_only": True,
    }
