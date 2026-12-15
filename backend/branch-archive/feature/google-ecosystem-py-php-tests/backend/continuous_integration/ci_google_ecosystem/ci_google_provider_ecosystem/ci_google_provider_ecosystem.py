#!/usr/bin/env python3
"""Validate Google's official provider-source registry and optional live Discovery API data.

This runner deliberately does not query GitHub, repository metadata services, or
SUPREMESETUHUB runtime services for provider facts. Offline mode validates source
provenance and parser contracts. --live reads Google's public API Discovery directory.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[4]
REGISTRY = ROOT / "backend/global_ecosystem/google_ecosystem/official_source_registry.json"
SYNC_MODULE = ROOT / "backend/global_ecosystem/google_ecosystem/official_source_sync.py"
DISCOVERY_URL = "https://discovery.googleapis.com/discovery/v1/apis"
OFFICIAL_SUFFIXES = (
    "google.com", "googleapis.com", "google.dev", "android.com",
    "youtube.com", "chrome.com", "google",
)


def is_official_google_url(url: str) -> bool:
    from urllib.parse import urlparse
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower().rstrip(".")
    return (
        parsed.scheme == "https"
        and bool(host)
        and not parsed.username
        and not parsed.password
        and any(host == suffix or host.endswith("." + suffix) for suffix in OFFICIAL_SUFFIXES)
    )


def load_registry() -> dict:
    if not REGISTRY.is_file():
        raise FileNotFoundError(f"Google official source registry missing: {REGISTRY}")
    payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if payload.get("provider") != "Google":
        raise ValueError("Registry provider must be exactly Google")
    sources = payload.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("Registry must contain a non-empty sources array")
    ids = [item.get("id") for item in sources]
    if any(not isinstance(value, str) or not value.strip() for value in ids):
        raise ValueError("Every official source requires a non-empty id")
    if len(ids) != len(set(ids)):
        raise ValueError("Official source IDs must be unique")
    for item in sources:
        url = item.get("url", "")
        if not is_official_google_url(url):
            raise ValueError(f"Non-Google or unsafe official source URL: {url}")
        if item.get("repository_snapshot_path") and not isinstance(item["repository_snapshot_path"], str):
            raise ValueError("Snapshot path metadata must be a string when present")
    discovery = next((item for item in sources if item.get("id") == "google_api_discovery"), None)
    if not discovery or discovery.get("url") != DISCOVERY_URL:
        raise ValueError("Canonical Google API Discovery source is missing or has changed")
    return payload


def load_sync_module():
    if not SYNC_MODULE.is_file():
        raise FileNotFoundError(f"Google official source sync module missing: {SYNC_MODULE}")
    spec = importlib.util.spec_from_file_location("google_official_source_sync", SYNC_MODULE)
    if spec is None or spec.loader is None:
        raise ImportError("Unable to load official Google source-sync module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_discovery_parser(module) -> None:
    sample = {
        "kind": "discovery#directoryList",
        "discoveryVersion": "v1",
        "items": [{
            "name": "Drive", "id": "drive", "version": "v3", "revision": "20260101",
            "title": "Drive API", "description": "Google Drive API",
            "documentationLink": "https://developers.google.com/workspace/drive/api",
            "discoveryRestUrl": "https://www.googleapis.com/discovery/v1/apis/drive/v3/rest",
            "preferred": True, "kind": "discovery#directoryItem",
        }],
    }
    records = module._normalize_api_discovery(sample)
    if len(records) != 1 or records[0].get("api_id") != "drive" or records[0].get("version") != "v3":
        raise AssertionError("Google API Discovery parser did not preserve API/version identity")
    if "not a product count" not in records[0].get("count_semantics", ""):
        raise AssertionError("API/version count semantics must not be presented as product counts")


def fetch_live_discovery() -> dict:
    request = Request(
        DISCOVERY_URL,
        headers={"Accept": "application/json", "User-Agent": "SUPREMESETUHUB-Google-Provider-CI/1.0"},
    )
    with urlopen(request, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    items = payload.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("Google API Discovery returned no API/version records")
    if not payload.get("discoveryVersion"):
        raise ValueError("Google API Discovery response is missing discoveryVersion")
    return {
        "source": DISCOVERY_URL,
        "discovery_version": payload["discoveryVersion"],
        "api_version_records": len(items),
        "provider": "Google",
        "live_fetch": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Fetch Google's public API Discovery directory")
    args = parser.parse_args()
    try:
        registry = load_registry()
        sync = load_sync_module()
        validate_discovery_parser(sync)
        print(f"GOOGLE PROVIDER CI: registry PASS ({len(registry['sources'])} official source records)")
        print("GOOGLE PROVIDER CI: provenance PASS (Google-owned HTTPS domains only)")
        print("GOOGLE PROVIDER CI: Discovery parser PASS (API/version identity preserved)")
        if args.live:
            live = fetch_live_discovery()
            print("GOOGLE PROVIDER CI: LIVE GOOGLE SOURCE PASS")
            print(json.dumps(live, ensure_ascii=False, sort_keys=True))
        else:
            print("GOOGLE PROVIDER CI: offline mode; no live Google request was made")
        return 0
    except Exception as exc:
        print(f"GOOGLE PROVIDER CI: FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
