"""Parser and opt-in fetcher for Google's official API Discovery Directory."""
from __future__ import annotations

import json
from typing import Any, Callable
from urllib.request import Request, urlopen

DISCOVERY_DIRECTORY_URL = "https://www.googleapis.com/discovery/v1/apis"
DISCOVERY_DOCUMENTATION_URL = "https://developers.google.com/discovery/v1/getting_started"
MAX_DISCOVERY_BYTES = 10 * 1024 * 1024


def normalize_discovery_directory(document: dict[str, Any]) -> list[dict[str, Any]]:
    """Normalize official Discovery Directory items without fabricating fields."""
    if not isinstance(document, dict):
        raise TypeError("DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT")
    items = document.get("items", [])
    if not isinstance(items, list):
        raise ValueError("DISCOVERY_ITEMS_MUST_BE_A_LIST")
    normalized: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            continue
        api_id, name, version = item.get("id"), item.get("name"), item.get("version")
        if not all(isinstance(v, str) and v.strip() for v in (api_id, name, version)):
            continue
        if api_id in seen:
            continue
        seen.add(api_id)
        normalized.append({
            "api_id": api_id, "api_name": name, "version": version,
            "title": item.get("title"), "description": item.get("description"),
            "discovery_rest_url": item.get("discoveryRestUrl"),
            "documentation_url": item.get("documentationLink"),
            "preferred": item.get("preferred"), "source_url": DISCOVERY_DIRECTORY_URL,
            "verification_status": "OFFICIAL_DIRECTORY_ENTRY",
            "live_connection_verified": False,
        })
    return normalized


def fetch_official_discovery_directory(
    *,
    timeout_seconds: float = 15,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Fetch public API metadata only; this does not authenticate to product APIs."""
    if not isinstance(timeout_seconds, (int, float)) or timeout_seconds <= 0:
        raise ValueError("DISCOVERY_TIMEOUT_MUST_BE_POSITIVE")
    request = Request(
        DISCOVERY_DIRECTORY_URL,
        headers={"Accept": "application/json", "User-Agent": "SupremeSetuHub-Google-API-Catalog/1.0"},
    )
    fetch = opener or urlopen
    try:
        with fetch(request, timeout=float(timeout_seconds)) as response:
            status = getattr(response, "status", 200)
            if status < 200 or status >= 300:
                raise RuntimeError("GOOGLE_DISCOVERY_DIRECTORY_HTTP_ERROR")
            raw = response.read(MAX_DISCOVERY_BYTES + 1)
    except Exception:
        raise RuntimeError("GOOGLE_DISCOVERY_DIRECTORY_FETCH_FAILED") from None
    if len(raw) > MAX_DISCOVERY_BYTES:
        raise RuntimeError("GOOGLE_DISCOVERY_DIRECTORY_RESPONSE_TOO_LARGE")
    try:
        document = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("GOOGLE_DISCOVERY_DIRECTORY_INVALID_JSON") from None
    if not isinstance(document, dict) or not isinstance(document.get("items", []), list):
        raise ValueError("GOOGLE_DISCOVERY_DIRECTORY_INVALID_DOCUMENT")
    return document


class GoogleOfficialAPICatalogManager:
    PROVIDER = "GOOGLE"
    LAYER = "API"

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER, "layer": self.LAYER,
            "discovery_directory_url": DISCOVERY_DIRECTORY_URL,
            "documentation_url": DISCOVERY_DOCUMENTATION_URL,
            "requires_official_directory_payload": True,
            "network_fetch_performed": False, "live_api_connection_verified": False,
        }

    def list_apis(self, discovery_document: dict[str, Any]) -> list[dict[str, Any]]:
        return normalize_discovery_directory(discovery_document)

    def fetch_apis(self, *, timeout_seconds: float = 15) -> list[dict[str, Any]]:
        """Fetch and normalize the public directory on explicit caller request."""
        return normalize_discovery_directory(
            fetch_official_discovery_directory(timeout_seconds=timeout_seconds)
        )


__all__ = [
    "DISCOVERY_DIRECTORY_URL",
    "DISCOVERY_DOCUMENTATION_URL",
    "GoogleOfficialAPICatalogManager",
    "fetch_official_discovery_directory",
    "normalize_discovery_directory",
]
