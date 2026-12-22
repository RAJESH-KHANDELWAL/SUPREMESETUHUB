"""Offline, read-only validator for Google-owned provider catalogue data."""
from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
ALLOWED_HOSTS = {
    "about.google",
    "developers.google.com",
    "cloud.google.com",
    "docs.cloud.google.com",
    "google.com",
}


def _read_json(filename: str) -> dict:
    with (ROOT / filename).open("r", encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"INVALID_JSON_OBJECT:{filename}")
    return value


def validate() -> dict:
    sources_doc = _read_json("official_sources.json")
    catalog = _read_json("provider_catalog.json")
    sources = sources_doc.get("sources")
    records = catalog.get("records")
    if sources_doc.get("provider") != "Google" or catalog.get("provider") != "Google":
        raise ValueError("PROVIDER_MUST_BE_GOOGLE")
    if not isinstance(sources, list) or not sources:
        raise ValueError("OFFICIAL_GOOGLE_SOURCES_REQUIRED")
    if not isinstance(records, list):
        raise ValueError("PROVIDER_RECORDS_MUST_BE_A_LIST")

    source_ids = set()
    for source in sources:
        if not isinstance(source, dict) or source.get("owner") != "Google":
            raise ValueError("NON_GOOGLE_SOURCE_REJECTED")
        source_id = source.get("source_id")
        parsed = urlparse(source.get("url", ""))
        if not source_id or parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
            raise ValueError("INVALID_OFFICIAL_GOOGLE_SOURCE")
        source_ids.add(source_id)

    seen = set()
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("INVALID_PROVIDER_RECORD")
        name = record.get("official_name")
        url = urlparse(record.get("official_url", ""))
        refs = record.get("source_ids")
        if not name or name in seen:
            raise ValueError("MISSING_OR_DUPLICATE_OFFICIAL_NAME")
        if url.scheme != "https" or url.hostname not in ALLOWED_HOSTS:
            raise ValueError("NON_GOOGLE_PRODUCT_URL_REJECTED")
        if not isinstance(refs, list) or not refs or not set(refs).issubset(source_ids):
            raise ValueError("PRODUCT_SOURCE_REFERENCE_INVALID")
        if record.get("lifecycle_status") not in {"unknown", "preview", "generally_available", "deprecated", "retired"}:
            raise ValueError("UNSUPPORTED_LIFECYCLE_VALUE")
        if record.get("country_availability") not in {"unknown", "global", "country_specific"}:
            raise ValueError("UNSUPPORTED_AVAILABILITY_VALUE")
        seen.add(name)

    return {
        "provider": "Google",
        "status": "official_source_catalog_valid",
        "source_count": len(sources),
        "record_count": len(records),
        "inventory_scope": catalog.get("inventory_scope"),
        "completeness": catalog.get("completeness"),
        "live_google_connection_verified": False,
    }


if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
