"""Adobe first-party source registry and provenance policy.

This module describes authoritative Adobe-owned discovery sources. It does not
scrape, authenticate to, or claim live connectivity with Adobe services.
"""
from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

REGISTRY_PATH = Path(__file__).with_name("adobe_official_data_sources.json")


def load_registry() -> dict:
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def is_allowed_official_url(url: str, registry: dict | None = None) -> bool:
    """Return True only for HTTPS URLs on the explicit Adobe first-party allowlist."""
    registry = registry or load_registry()
    parsed = urlparse(url)
    return (
        parsed.scheme == "https"
        and bool(parsed.hostname)
        and parsed.hostname.lower() in set(registry["allowed_hosts"])
        and not parsed.username
        and not parsed.password
    )


def validate_source_registry(registry: dict | None = None) -> list[str]:
    """Return validation errors; an empty list means the registry contract passes."""
    registry = registry or load_registry()
    errors: list[str] = []
    if registry.get("authority_policy") != "ADOBE_FIRST_PARTY_ONLY":
        errors.append("authority_policy must be ADOBE_FIRST_PARTY_ONLY")
    if not registry.get("sources"):
        errors.append("at least one official Adobe source is required")
    seen: set[str] = set()
    for source in registry.get("sources", []):
        source_id = source.get("id", "")
        if not source_id or source_id in seen:
            errors.append(f"missing or duplicate source id: {source_id!r}")
        seen.add(source_id)
        if not is_allowed_official_url(source.get("url", ""), registry):
            errors.append(f"source URL is not on the official HTTPS allowlist: {source_id}")
    required = {"source_id", "source_url", "retrieved_at_utc", "record_status"}
    if not required.issubset(set(registry.get("provenance_required", []))):
        errors.append("provenance_required is missing mandatory audit fields")
    return errors
