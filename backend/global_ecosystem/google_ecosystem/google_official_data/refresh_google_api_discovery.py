"""Explicitly download and archive Google's official API Discovery directory.

Run from repository root:
    python -m backend.global_ecosystem.google_ecosystem.google_official_data.refresh_google_api_discovery

This is the only module in this package that performs a network request. Importing
it has no side effects. It archives API-version records, not product records.
"""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE_URL = "https://discovery.googleapis.com/discovery/v1/apis?preferred=false"
OUTPUT = Path(__file__).with_name("google_api_discovery_directory.json")

def refresh() -> dict:
    request = Request(
        SOURCE_URL,
        headers={"Accept": "application/json", "User-Agent": "SUPREMESETUHUB-Google-Catalogue-Sync/1.0"},
    )
    with urlopen(request, timeout=45) as response:
        payload = json.load(response)
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
        raise ValueError("GOOGLE_DISCOVERY_RESPONSE_MISSING_ITEMS")
    items = payload["items"]
    invalid = [
        index for index, item in enumerate(items)
        if not isinstance(item, dict)
        or not all(isinstance(item.get(key), str) and item[key].strip() for key in ("id", "name", "version"))
    ]
    if invalid:
        raise ValueError(f"INVALID_API_DISCOVERY_RECORDS_AT_INDEXES: {invalid[:20]}")
    archived = {
        "schema_version": 1,
        "provider": "Google",
        "catalog_id": "GOOGLE_API_DISCOVERY_DIRECTORY",
        "source_url": SOURCE_URL,
        "documentation_url": "https://developers.google.com/discovery",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "snapshot_status": "OFFICIAL_ENDPOINT_SNAPSHOT",
        "count": len(items),
        "api_version_entry_count": len(items),
        "count_semantics": "Official API-version directory entries; one API may have multiple versions. Not a Google product count.",
        "items": items,
        "live_fetch_performed": True,
    }
    OUTPUT.write_text(json.dumps(archived, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return {"output": str(OUTPUT), "api_version_entry_count": len(items), "retrieved_at_utc": archived["retrieved_at_utc"]}

if __name__ == "__main__":
    print(json.dumps(refresh(), indent=2))
