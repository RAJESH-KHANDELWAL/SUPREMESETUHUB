"""Offline tests for Google's official source synchronizer."""
import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem.official_source_sync import (
    SOURCES,
    _is_official_google_url,
    _normalize_api_discovery,
    _normalize_html,
)


def test_sync_registry_contains_only_the_nine_explicitly_enabled_sources():
    expected_enabled_ids = {
        "about_google_products",
        "google_cloud_products",
        "google_cloud_product_reference",
        "android_developers",
        "firebase_docs",
        "maps_platform_docs",
        "google_ads_api",
        "youtube_developer_docs",
        "google_cloud_api_docs",
    }
    assert set(SOURCES) == expected_enabled_ids
    assert all(url.startswith("https://") for url in SOURCES.values())


def test_api_discovery_is_registered_but_not_enabled_for_sync():
    registry_path = Path(__file__).resolve().parents[2] / "global_ecosystem/google_ecosystem/official_source_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    source = next(
        item for item in registry["sources"]
        if item["id"] == "google_api_discovery"
    )
    assert source["url"] == "https://discovery.googleapis.com/discovery/v1/apis"
    assert source["sync_enabled"] is False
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
