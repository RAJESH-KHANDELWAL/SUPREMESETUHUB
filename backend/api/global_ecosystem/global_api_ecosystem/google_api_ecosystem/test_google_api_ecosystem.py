"""Structural and behavior tests for Google's API ecosystem registry."""
from __future__ import annotations

from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.product_catalog import GOOGLE_API_PRODUCTS\n\nfrom backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem import (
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
    registered_ids = [item["id"] for item in GOOGLE_API_ECOSYSTEM["children"]]

    assert len(grouped_ids) == len(set(grouped_ids))
    assert set(grouped_ids) == set(registered_ids)


def test_api_manager_does_not_claim_live_connectivity():
    manager = get_manager()
    status = manager.status()
    assert status["api_count"] == 129
    assert status["product_count"] == 129
    assert status["api_family_count"] == 23
    assert manager.list_products()["count"] == 129
    assert status["live_connection_verified"] is False
    assert manager.get_api("gmail")["folder"] == "google_gmail_api_ecosystem"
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



def test_canonical_api_product_catalog_matches_core_and_existing_packages():
    import json

    api_root = Path(__file__).resolve().parent
    repository_root = api_root.parents[4]
    core_index_path = (
        repository_root
        / "backend/core/global_ecosystem/global_core_ecosystem/"
        "google_core_ecosystem/product_ecosystem_index.json"
    )
    assert core_index_path.is_file(), "Canonical Google Core product index is missing"
    core_index = json.loads(core_index_path.read_text(encoding="utf-8"))
    core_ids = {item["product_id"] for item in core_index["product_ecosystems"]}

    product_ids = [item["product_id"] for item in GOOGLE_API_PRODUCTS]
    api_folders = [item["api_folder"] for item in GOOGLE_API_PRODUCTS]

    assert len(GOOGLE_API_PRODUCTS) == 129
    assert len(product_ids) == len(set(product_ids)) == 129
    assert len(api_folders) == len(set(api_folders)) == 129
    assert set(product_ids) == core_ids

    for folder in api_folders:
        package = api_root / folder
        assert package.is_dir(), f"Missing canonical API package: {folder}"
        assert (package / "manager.py").is_file(), f"Missing Python manager: {folder}"
        assert (package / "manager.php").is_file(), f"Missing PHP manager: {folder}"


def test_api_catalog_never_claims_unverified_live_connectivity():
    for product in GOOGLE_API_PRODUCTS:
        assert product["live_connection_verified"] is False
        assert product["api_status"] in {
            "NOT_VERIFIED",
            "NO_OFFICIAL_API_RECORDED",
        }
