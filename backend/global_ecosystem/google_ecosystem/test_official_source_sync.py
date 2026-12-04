"""Offline tests for Google's official source synchronizer."""
from backend.global_ecosystem.google_ecosystem.official_source_sync import (
    SOURCES, _normalize_api_discovery, _normalize_html,
)

def test_source_registry_contains_six_google_official_sources():
    assert len(SOURCES) == 6
    assert all(url.startswith("https://") for url in SOURCES.values())

def test_api_discovery_keeps_versions_as_separate_records():
    rows = _normalize_api_discovery({"items": [
        {"name": "drive", "id": "drive:v3", "version": "v3"},
        {"name": "drive", "id": "drive:v2", "version": "v2"},
    ]})
    assert len(rows) == 2
    assert {row["version"] for row in rows} == {"v2", "v3"}
    assert all("API/version" in row["count_semantics"] for row in rows)

def test_html_extraction_excludes_non_google_hosts():
    html = '<a href="https://cloud.google.com/products">Cloud</a><a href="https://example.org">External</a>'
    rows = _normalize_html("google_cloud_products", html)
    assert [row["name"] for row in rows] == ["Cloud"]

def test_sync_is_opt_in_and_manager_exposes_explicit_entrypoint():
    from backend.global_ecosystem.google_ecosystem.manager import get_manager
    status = get_manager().status()
    assert status["official_source_sync_available"] is True
    assert status["live_google_api_discovery_fetched"] is False
