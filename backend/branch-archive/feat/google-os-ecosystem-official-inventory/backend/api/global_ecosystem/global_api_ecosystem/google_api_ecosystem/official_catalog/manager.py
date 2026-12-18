"""Parser and facade for Google's official API Discovery Directory."""
from __future__ import annotations
from typing import Any

DISCOVERY_DIRECTORY_URL = "https://www.googleapis.com/discovery/v1/apis"
DISCOVERY_DOCUMENTATION_URL = "https://developers.google.com/discovery/v1/getting_started"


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
