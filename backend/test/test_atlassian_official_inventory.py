"""Regression tests for the Atlassian official product and API family inventory."""
import importlib
from pathlib import Path

from backend.core.global_ecosystem.global_core_ecosystem.atlassian_core_ecosystem.catalog import get_atlassian_core_catalog
from backend.core.global_ecosystem.global_core_ecosystem.atlassian_core_ecosystem.product_catalog import list_atlassian_offerings
from backend.core.global_ecosystem.global_core_ecosystem.atlassian_core_ecosystem.manager import get_manager as get_core_manager
from backend.api.global_ecosystem.global_api_ecosystem.atlassian_api_ecosystem.atlassian_api_ecosystem import get_atlassian_api_ecosystem
from backend.api.global_ecosystem.global_api_ecosystem.atlassian_api_ecosystem.manager import get_manager as get_api_manager

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_atlassian_core_inventory_and_root_managers():
    catalog = get_atlassian_core_catalog()
    offerings = list_atlassian_offerings()
    assert catalog["provider"] == "atlassian"
    assert len(catalog["children"]) == 27
    assert len(offerings) == 27
    manager = get_core_manager()
    assert manager.status()["success"] is True
    assert manager.health()["product_family_count"] == 27
    assert manager.list_products()["count"] == 27
    assert manager.list_offerings()["count"] == 27
    assert manager.health()["live_connections_verified"] == 0


def test_every_official_product_family_has_python_and_php_managers():
    for item in get_atlassian_core_catalog()["children"]:
        folder = REPO_ROOT / item["core_module"]
        py_manager = folder / "manager.py"
        php_manager = folder / "manager.php"
        assert py_manager.is_file(), str(py_manager)
        assert php_manager.is_file(), str(php_manager)
        compile(py_manager.read_text(encoding="utf-8"), str(py_manager), "exec")


def test_atlassian_lifecycle_sensitive_products_are_explicit():
    by_id = {item["id"]: item for item in list_atlassian_offerings()}
    assert by_id["ATLASSIAN-OPSGENIE-CORE-ECOSYSTEM"]["end_of_support_date"] == "2027-04-05"
    assert by_id["ATLASSIAN-FISHEYE-CORE-ECOSYSTEM"]["end_of_support_date"] == "2028-05-15"
    assert by_id["ATLASSIAN-CRUCIBLE-CORE-ECOSYSTEM"]["end_of_support_date"] == "2028-05-15"
    assert by_id["ATLASSIAN-PLATFORM-EXPERIENCES-CORE-ECOSYSTEM"]["lifecycle_status"] == "ATLAS_BRAND_RETIRED_FEATURES_MIGRATED"


def test_atlassian_api_inventory_and_root_managers():
    catalog = get_atlassian_api_ecosystem()
    assert len(catalog["api_family_paths"]) == 23
    assert len(catalog["products"]) == 23
    manager = get_api_manager()
    assert manager.status()["api_family_count"] == 23
    assert manager.status()["live_connection_verified"] is False


def test_every_official_api_family_has_python_and_php_managers():
    root = REPO_ROOT / "backend/api/global_ecosystem/global_api_ecosystem/atlassian_api_ecosystem"
    for family in get_atlassian_api_ecosystem()["api_family_paths"]:
        folder = root / family
        py_manager = folder / "manager.py"
        php_manager = folder / "manager.php"
        assert py_manager.is_file(), str(py_manager)
        assert php_manager.is_file(), str(php_manager)
        compile(py_manager.read_text(encoding="utf-8"), str(py_manager), "exec")


def test_new_core_package_exports_resolve():
    root = "backend.core.global_ecosystem.global_core_ecosystem.atlassian_core_ecosystem"
    for slug in (
        "jira_product_discovery", "jira_align", "loom", "rovo", "rovo_dev",
        "trello", "compass", "statuspage", "bamboo", "sourcetree",
        "pipelines", "dx", "focus", "talent", "guard", "assets",
        "customer_service_management", "opsgenie", "crowd", "fisheye", "crucible", "platform_experiences",
    ):
        package = importlib.import_module(f"{root}.atlassian_{slug}_core_ecosystem")
        manager = package.get_manager()
        assert manager.status()["success"] is True
        assert manager.status()["product_id"] == slug
