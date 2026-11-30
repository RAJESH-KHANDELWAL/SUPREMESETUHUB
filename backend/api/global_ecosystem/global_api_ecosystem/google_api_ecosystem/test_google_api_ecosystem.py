"""Structural and behavior tests for Google's API ecosystem registry."""
from __future__ import annotations

from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    get_manager,
)




def test_google_api_hierarchy_has_provider_work_and_api_ecosystem():
    hierarchy = get_manager().hierarchy()
    assert hierarchy["provider"] == "Google"
    assert hierarchy["provider_api_work"].startswith("Google APIs")
    assert hierarchy["api_ecosystem"] == "GOOGLE API ECOSYSTEM"
    assert hierarchy["api_path"].endswith("/google_api_ecosystem")
    assert len(hierarchy["service_groups"]) == 5


def test_every_registered_api_has_one_existing_package_directory():
    children = GOOGLE_API_ECOSYSTEM["children"]
    ids = [item["id"] for item in children]
    folders = [item["folder"] for item in children]

    assert len(children) == 23
    assert len(ids) == len(set(ids))
    assert len(folders) == len(set(folders))

    api_root = Path(__file__).resolve().parent
    for folder in folders:
        package = api_root / folder
        assert package.is_dir(), f"Missing registered API package: {folder}"
        assert (package / "service.py").is_file(), f"Missing API service implementation: {folder}"


def test_api_groups_cover_every_registered_api_exactly_once():
    groups = GOOGLE_API_ECOSYSTEM["api_service_groups"]
    grouped_ids = [api_id for api_ids in groups.values() for api_id in api_ids]
    registered_ids = [item["id"] for item in GOOGLE_API_ECOSYSTEM["children"] if item.get("status") != "COMPATIBILITY_ALIAS"]

    assert len(grouped_ids) == len(set(grouped_ids))
    assert set(grouped_ids) == set(registered_ids)


def test_api_manager_does_not_claim_live_connectivity():
    manager = get_manager()
    status = manager.status()
    assert status["api_count"] == 22
    assert status["registered_package_count"] == 23
    assert status["compatibility_alias_count"] == 1
    assert status["live_connection_verified"] is False
    assert manager.get_api("gmail")["folder"] == "google_gmail_api_ecosystem"
    assert manager.get_api("contacts")["alias_of"] == "people"
    assert manager.get_api("unknown-google-api") is None



def test_every_registered_api_exports_a_product_adapter():
    import importlib

    package_root = (
        "backend.api.global_ecosystem.global_api_ecosystem."
        "google_api_ecosystem"
    )
    for item in GOOGLE_API_ECOSYSTEM["children"]:
        module = importlib.import_module(
            f"{package_root}.{item['folder']}.service"
        )
        adapter = getattr(module, "APIService")
        assert adapter.API_ROOT.startswith("https://"), item["id"]
        assert callable(adapter), item["id"]


def test_api_catalog_uses_the_canonical_root_path():
    groups = get_manager().list_groups()
    expected = (
        "backend/api/global_ecosystem/global_api_ecosystem/"
        "google_api_ecosystem"
    )
    assert groups["api_path"] == expected


def test_shared_transport_rejects_absolute_and_traversal_paths():
    import pytest
    from .transport import GoogleRESTAPIService

    adapter = GoogleRESTAPIService()
    adapter.API_ROOT = "https://example.googleapis.com/v1"
    with pytest.raises(ValueError, match="API_PATH_MUST_BE_RELATIVE"):
        adapter.build_url("../other")
    with pytest.raises(ValueError, match="API_PATH_MUST_BE_RELATIVE"):
        adapter.build_url("https://attacker.example/path")
