from pathlib import Path
import json
import sys

CORE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = CORE_ROOT.parents[4]
CORE_PACKAGE_ROOT = CORE_ROOT.parents[1]
API_ROOT = REPO_ROOT / "backend" / "api" / "global_ecosystem" / "global_api_ecosystem" / "adobe_api_ecosystem"
sys.path.insert(0, str(CORE_PACKAGE_ROOT))
sys.path.insert(0, str(API_ROOT))

from global_core_ecosystem.adobe_core_ecosystem.official_product_catalog import PRODUCT_NAMES, get_catalog as get_product_catalog
from global_core_ecosystem.adobe_core_ecosystem.official_source_registry import (
    is_allowed_official_url,
    load_registry,
    validate_source_registry,
)
from official_api_reference_catalog import API_NAMES, get_catalog as get_api_catalog
from global_core_ecosystem.adobe_core_ecosystem.catalog import get_adobe_core_catalog
from global_core_ecosystem.adobe_core_ecosystem.domain_catalog import list_adobe_domain_inventory
from global_core_ecosystem.adobe_core_ecosystem.domain_runtime import AdobeCoreDomainManager


def test_official_product_catalog_is_unique_and_source_backed():
    global_snapshot = json.loads((CORE_ROOT / "adobe_global_product_catalog.json").read_text(encoding="utf-8"))
    expected_names = tuple(entry["name"] for entry in global_snapshot["entries"])
    assert len(PRODUCT_NAMES) == global_snapshot["listed_name_count"] == 99
    assert len(set(PRODUCT_NAMES)) == len(PRODUCT_NAMES)
    assert PRODUCT_NAMES == expected_names
    assert all(item["source_url"] == global_snapshot["source_url"] for item in get_product_catalog())
    assert all(item["catalogue_snapshot_date"] == global_snapshot["retrieved_on"] for item in get_product_catalog())


def test_experience_platform_api_reference_catalog_is_unique():
    assert len(API_NAMES) == 26
    assert len(set(API_NAMES)) == len(API_NAMES)
    assert all(item["api_status"] == "OFFICIAL_REFERENCE_LISTED" for item in get_api_catalog())
    assert all(item["live_connection_verified"] is False for item in get_api_catalog())


def test_official_source_registry_is_valid_and_first_party_only():
    registry = load_registry()
    assert registry["authority_policy"] == "ADOBE_FIRST_PARTY_ONLY"
    assert validate_source_registry(registry) == []
    assert all(is_allowed_official_url(source["url"], registry) for source in registry["sources"])
    assert is_allowed_official_url("https://business.adobe.com/products", registry)


def test_official_source_registry_rejects_non_adobe_and_unsafe_urls():
    registry = load_registry()
    assert not is_allowed_official_url("https://example.com/adobe/products", registry)
    assert not is_allowed_official_url("https://www.adobe.com.example.org/products", registry)
    assert not is_allowed_official_url("http://www.adobe.com/products/catalog.html", registry)
    assert not is_allowed_official_url("https://user:password@www.adobe.com/products/catalog.html", registry)


def test_official_source_registry_rejects_duplicate_ids_and_missing_provenance():
    registry = load_registry()
    registry["sources"].append(dict(registry["sources"][0]))
    registry["provenance_required"] = ["source_id", "source_url"]
    errors = validate_source_registry(registry)
    assert any("duplicate source id" in error for error in errors)
    assert any("provenance_required" in error for error in errors)


def test_each_registered_core_domain_uses_shared_runtime_contract():
    inventory = list_adobe_domain_inventory()
    assert inventory
    domain_ids = [item["domain_id"] for item in inventory]
    assert len(domain_ids) == len(set(domain_ids))
    for item in inventory:
        manager = AdobeCoreDomainManager(item["domain_id"])
        status = manager.status()
        offerings = manager.list_offerings()
        assert status["success"] is True, item["domain_id"]
        assert offerings["success"] is True, item["domain_id"]
        assert offerings["domain_id"] == item["domain_id"]
        assert offerings["count"] >= 1, item["domain_id"]
        assert status["live_connections_verified"] == 0


def test_all_71_adobe_manager_scaffolds_are_classified():
    reconciliation_path = CORE_ROOT / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"
    reconciliation = json.loads(reconciliation_path.read_text(encoding="utf-8"))
    scaffolds = reconciliation["unmapped_scaffolds"]
    assert len(scaffolds) == 71
    assert reconciliation["counts"]["classified_unmapped_scaffolds"] == 71
    assert all(item.get("classification") for item in scaffolds)
    assert all(item.get("matched_official_name") for item in scaffolds)
    assert all(item.get("recommended_action") for item in scaffolds)
    assert all(item.get("evidence", {}).get("checked_on") == "2026-12-18" for item in scaffolds)


def test_all_32_canonical_entries_are_classified_as_products_or_shared_domains():
    reconciliation_path = CORE_ROOT / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"
    reconciliation = json.loads(reconciliation_path.read_text(encoding="utf-8"))
    entries = reconciliation["canonical_catalog_packages"]
    assert len(entries) == 32
    assert reconciliation["counts"]["canonical_catalog_entries_classified"] == 32
    assert reconciliation["counts"]["canonical_commercial_product_or_family_entries"] == 20
    assert reconciliation["counts"]["canonical_legacy_product_review_entries"] == 0
    assert reconciliation["counts"]["canonical_shared_capability_or_platform_domains"] == 12
    assert all(item.get("classification") and item.get("official_status") for item in entries)
    assert all(item.get("evidence", {}).get("authority") == "ADOBE_FIRST_PARTY" for item in entries)
    assert all(item.get("evidence", {}).get("checked_on") == "2026-12-18" for item in entries)

    runtime_entries = get_adobe_core_catalog()["children"]
    assert len(runtime_entries) == 32
    by_key = {item["product_key"]: item for item in runtime_entries}
    for item in entries:
        runtime = by_key[item["product_key"]]
        assert runtime["classification"] == item["classification"]
        assert runtime["official_status"] == item["official_status"]
        assert runtime["standalone_product"] is (
            item["classification"] in {"PRODUCT", "PRODUCT_FAMILY", "PRODUCT_SERVICE", "PRODUCT_MAINTENANCE_MODE"}
        )
    assert by_key["adobe_xd"]["official_status"] == "OFFICIAL_PRODUCT_MAINTENANCE_MODE"


def test_all_32_canonical_package_manifests_match_the_catalog():
    reconciliation_path = CORE_ROOT / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"
    reconciliation = json.loads(reconciliation_path.read_text(encoding="utf-8"))
    catalog = get_adobe_core_catalog()
    runtime_by_key = {item["product_key"]: item for item in catalog["children"]}

    assert len(reconciliation["canonical_catalog_packages"]) == 32
    for item in reconciliation["canonical_catalog_packages"]:
        package_root = CORE_ROOT / item["package_directory"]
        manifest_path = package_root / "ecosystem_manifest.json"
        assert package_root.is_dir(), item["package_directory"]
        assert manifest_path.is_file(), item["package_directory"]
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        assert manifest["provider"] == "adobe", item["product_key"]
        assert manifest["product_key"] == item["product_key"], item["product_key"]
        assert manifest["ecosystem_id"] == runtime_by_key[item["product_key"]]["ecosystem_id"]
        assert runtime_by_key[item["product_key"]]["core_module"] == item["package_directory"]
        assert manifest["layer"] == "core", item["product_key"]
        assert (package_root / "manager.py").is_file(), item["product_key"]
        assert (package_root / "manager.php").is_file(), item["product_key"]
        assert (package_root / "service.py").is_file(), item["product_key"]
        assert manifest["live_connection_verified"] is False, item["product_key"]
        assert manifest["credentials_configured"] is False, item["product_key"]


def test_adobe_xd_is_retained_as_a_maintenance_mode_product():
    manifest_path = CORE_ROOT / "adobe_xd_core_ecosystem" / "ecosystem_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["product_lifecycle_status"] == "MAINTENANCE_MODE"
    from global_core_ecosystem.adobe_core_ecosystem.adobe_xd_core_ecosystem.service import adobe_xd_core_status
    status = adobe_xd_core_status()
    assert status["product_lifecycle_status"] == "MAINTENANCE_MODE"
    assert status["live_connection_verified"] is False
