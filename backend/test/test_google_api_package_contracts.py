"""Contract tests for matching Google Core and API product packages."""
from __future__ import annotations

from importlib import import_module
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    get_manager,
)


API_PACKAGE_ROOT = (
    "backend.api.global_ecosystem.global_api_ecosystem."
    "google_api_ecosystem"
)
REPOSITORY_BACKEND = Path(__file__).resolve().parents[1]
API_ROOT = (
    REPOSITORY_BACKEND
    / "api/global_ecosystem/global_api_ecosystem/google_api_ecosystem"
)
CORE_ROOT = (
    REPOSITORY_BACKEND
    / "core/global_ecosystem/global_core_ecosystem/google_core_ecosystem"
)


def test_all_23_api_packages_have_public_import_contracts():
    children = GOOGLE_API_ECOSYSTEM["children"]
    assert len(children) == 23
    for item in children:
        package_path = API_ROOT / item["folder"]
        assert (package_path / "__init__.py").is_file(), item["folder"]
        assert (package_path / "service.py").is_file(), item["folder"]

        package = import_module(f"{API_PACKAGE_ROOT}.{item['folder']}")
        adapter = getattr(package, "APIService")
        assert callable(adapter), item["id"]
        assert adapter.API_ROOT.startswith("https://"), item["id"]


def test_all_api_families_have_matching_core_product_packages():
    children = GOOGLE_API_ECOSYSTEM["children"]
    assert len(children) == 23
    for item in children:
        core_folder = item["folder"].removesuffix("_api_ecosystem") + "_core_ecosystem"
        core_package = CORE_ROOT / core_folder
        assert core_package.is_dir(), f"Missing matching CORE package: {core_folder}"
        assert (core_package / "service.py").is_file(), f"Missing CORE service: {core_folder}"


def test_google_api_registry_remains_catalog_only_until_live_verification():
    status = get_manager().status()
    assert status["api_count"] == 22
    assert status["registered_package_count"] == 23
    assert status["compatibility_alias_count"] == 1
    assert status["live_connection_verified"] is False
    assert status["api_calls_performed"] == 0



def test_all_23_core_packages_follow_the_shared_product_layout():
    required_directories = (
        "authentication", "capabilities", "docs", "events", "lifecycle",
        "models", "schemas", "security", "services", "tests",
    )
    for item in GOOGLE_API_ECOSYSTEM["children"]:
        core_folder = item["folder"].removesuffix("_api_ecosystem") + "_core_ecosystem"
        core_package = CORE_ROOT / core_folder
        for filename in ("__init__.py", "ecosystem_config.py", "ecosystem_manifest.json", "service.py"):
            assert (core_package / filename).is_file(), f"{core_folder}/{filename}"
        for directory in required_directories:
            assert (core_package / directory).is_dir(), f"{core_folder}/{directory}"
