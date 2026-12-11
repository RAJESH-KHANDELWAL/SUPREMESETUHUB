"""Offline tests for Google's official source synchronizer."""
import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem.official_source_sync import (
    SOURCES,
    _is_official_google_url,
    _normalize_api_discovery,
    _normalize_html,
)


def test_source_registry_contains_google_official_sources():
    # The source registry grows as new official Google source families are added.
    # Do not freeze its size to an outdated count.
    assert len(SOURCES) >= 10
    assert all(_is_official_google_url(url) for url in SOURCES.values())

    registry_path = Path(__file__).with_name("official_source_registry.json")
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    discovery = next(
        item for item in registry["sources"]
        if item["id"] == "google_api_discovery"
    )
    # Discovery is registered as an authoritative source but remains opt-in
    # until its API/version-specific refresh is explicitly enabled.
    assert discovery["sync_enabled"] is False
    assert "google_api_discovery" not in SOURCES


def test_api_discovery_keeps_versions_as_separate_records():
    rows = _normalize_api_discovery({"items": [
        {"name": "drive", "id": "drive:v3", "version": "v3"},
        {"name": "drive", "id": "drive:v2", "version": "v2"},
    ]})
    assert len(rows) == 2
    assert {row["version"] for row in rows} == {"v2", "v3"}
    assert all("API/version" in row["count_semantics"] for row in rows)


def test_html_extraction_excludes_non_google_hosts():
    html = (
        '<h2>Products</h2>'
        '<a href="https://cloud.google.com/products">Cloud</a>'
        '<a href="https://example.org">External</a>'
    )
    rows, headings = _normalize_html("google_cloud_products", html)
    assert [row["name"] for row in rows] == ["Cloud"]
    assert headings == ["Products"]


def test_official_url_filter_requires_https_and_google_owned_host():
    assert _is_official_google_url("https://developers.google.com/products")
    assert _is_official_google_url("https://discovery.googleapis.com/discovery/v1/apis")
    assert not _is_official_google_url("http://developers.google.com/products")
    assert not _is_official_google_url("https://google.example.org/products")


def test_sync_is_opt_in_and_manager_exposes_explicit_entrypoint():
    from backend.global_ecosystem.google_ecosystem.manager import get_manager
    status = get_manager().status()
    assert status["official_source_sync_available"] is True
    assert status["live_google_api_discovery_fetched"] is False
