"""Offline Adobe core checks."""

from __future__ import annotations

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "core", *sys.argv[1:]]))

import importlib.util
import json
import unittest
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.official_api_reference_catalog import (
    API_NAMES,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.official_api_reference_catalog import (
    get_catalog as get_api_catalog,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.adobe_creative_cloud_core_ecosystem.ecosystem_config import (
    LIVE_CONNECTION_ENABLED,
    PRODUCT_ID,
    PRODUCT_NAME,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.adobe_provider_governance_core_ecosystem import (
    get_manager as get_provider_governance_manager,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.catalog import (
    get_adobe_core_catalog,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.domain_catalog import (
    list_adobe_domain_inventory,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.domain_runtime import (
    AdobeCoreDomainManager,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.manager import (
    get_manager,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.official_product_catalog import (
    PRODUCT_NAMES,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.official_product_catalog import (
    get_catalog as get_product_catalog,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.official_source_registry import (
    is_allowed_official_url,
    load_registry,
    validate_source_registry,
)
from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.product_alias_registry import (
    get_product_alias,
    load_product_alias_registry,
    validate_product_alias_registry,
)


REPO_ROOT = Path(__file__).resolve().parents[6]
CORE_ROOT = REPO_ROOT / "backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem"


def test_catalog_and_domain_inventory_are_consistent():
    catalog = get_adobe_core_catalog()
    domains = list_adobe_domain_inventory()
    assert catalog["ecosystem_id"] == "ADOBE-CORE-ECOSYSTEM"
    assert len(catalog["children"]) == catalog["product_domain_count"]
    assert len(domains) == len(catalog["children"]) + 1
    assert len({domain["domain_id"] for domain in domains}) == len(domains)


def test_core_api_family_mappings_are_product_specific():
    catalog = get_adobe_core_catalog()
    by_key = {item["product_key"]: item for item in catalog["children"]}
    expected = {
        "analytics": "adobe_analytics_api_ecosystem",
        "acrobat_pdf": ("adobe_pdf_services_api_ecosystem", "adobe_acrobat_sign_api_ecosystem"),
        "frame_io": "adobe_video_frameio_api_ecosystem",
        "firefly": "adobe_firefly_services_api_ecosystem",
        "commerce": "adobe_commerce_api_ecosystem",
        "assets_and_dam": "adobe_creative_cloud_assets_api_ecosystem",
        "identity_and_access": "adobe_oauth_identity_ecosystem",
    }
    api_root = REPO_ROOT / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
    for product_key, families in expected.items():
        item = by_key[product_key]
        if isinstance(families, str):
            families = (families,)
        expected_refs = [
            f"backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/{family}"
            for family in families
        ]
        assert item["api_catalog_refs"] == expected_refs
        assert all((api_root / family).is_dir() for family in families)
    for product_key in ("experience_cloud", "marketo", "aem", "creative_cloud"):
        assert by_key[product_key]["api_catalog_refs"] == []
        assert by_key[product_key]["api_mapping_status"] == "NO_DIRECT_API_FAMILY_MAPPED"


def test_manager_exposes_google_parallel_surface():
    manager = get_manager()
    assert manager.status()["ecosystem_id"] == "ADOBE-CORE-ECOSYSTEM"
    health = manager.health()
    assert health["live_connections_verified"] == 0
    assert health["catalog_registered_product_family_count"] == len(get_adobe_core_catalog()["children"])
    assert health["runtime_enabled_product_family_count"] == 0
    assert all(item["catalog_registered"] is True for item in get_adobe_core_catalog()["children"])
    assert all(item["runtime_enabled"] is False for item in get_adobe_core_catalog()["children"])
    assert manager.list_products()["count"] == len(get_adobe_core_catalog()["children"])
    assert manager.list_domains()["domain_count"] == len(list_adobe_domain_inventory())
    assert manager.list_domain_inventory()


def test_product_domain_manager_discovers_registered_family():
    manager = AdobeCoreDomainManager("PHOTOSHOP")
    status = manager.status()
    assert status["success"]
    assert status["domain_id"] == "PHOTOSHOP"
    # A registered metadata scaffold must not be reported as a live/implemented integration.
    assert status["status"] == "CORE_SCAFFOLDED"
    assert status["runtime_status"] == "DISCOVERY_ONLY"
    assert status["registered"] is True
    assert status["live_connections_verified"] == 0
    assert status["api_calls_performed"] == 0
    offerings = manager.list_offerings()
    assert offerings["count"] == 1
    assert offerings["offerings"][0]["product_key"] == "photoshop"


def test_provider_governance_domain_is_available():
    manager = AdobeCoreDomainManager("PROVIDER_GOVERNANCE")
    assert manager.status()["success"]
    assert manager.list_offerings()["count"] == 1


def test_unknown_domain_fails_explicitly():
    try:
        AdobeCoreDomainManager("NOT_A_REAL_DOMAIN")
    except ValueError as exc:
        assert "UNKNOWN_ADOBE_CORE_DOMAIN" in str(exc)
    else:
        raise AssertionError("Unknown domain should raise ValueError")


def test_provider_governance_package_matches_google_domain_manager_pattern():
    manager = get_provider_governance_manager()
    status = manager.status()
    offerings = manager.list_offerings()
    assert status["success"] is True
    assert status["domain_id"] == "PROVIDER_GOVERNANCE"
    assert status["runtime_status"] == "DISCOVERY_ONLY"
    assert offerings["count"] == 1
    assert offerings["offerings"][0]["provider"] == "adobe"
    assert status["live_connections_verified"] == 0
    assert status["api_calls_performed"] == 0


def test_global_and_business_product_catalogs_are_separate_and_source_scoped():
    package_dir = CORE_ROOT
    global_catalog = json.loads(
        (package_dir / "adobe_global_product_catalog.json").read_text(encoding="utf-8")
    )
    business_catalog = json.loads(
        (package_dir / "adobe_for_business_product_catalog.json").read_text(encoding="utf-8")
    )

    assert global_catalog["catalog_scope"] == "global"
    assert global_catalog["displayed_result_count"] == 99
    assert global_catalog["listed_name_count"] == 99
    assert len(global_catalog["entries"]) == 99
    assert len({entry["name"] for entry in global_catalog["entries"]}) == 99

    assert business_catalog["catalog_scope"] == "adobe_for_business"
    assert business_catalog["displayed_result_count"] == 43
    assert business_catalog["listed_name_count"] == 43
    assert len(business_catalog["entries"]) == 43
    assert len({entry["name"] for entry in business_catalog["entries"]}) == 43

    partner_entries = [
        entry
        for entry in business_catalog["entries"]
        if entry["record_type"] == "partner_listing_not_adobe_owned"
    ]
    assert [entry["name"] for entry in partner_entries] == ["Semrush"]
    assert all(entry["api_status"] == "not_assessed" for entry in global_catalog["entries"])
    assert all(entry["api_status"] == "not_assessed" for entry in business_catalog["entries"])


def test_catalog_workflow_validation_handles_malformed_inputs():
    from backend.global_ecosystem.adobe_ecosystem.validators import (
        validate_workflow_request,
    )

    base = {"product": "photoshop", "operation": "export"}
    for payload in (
        None,
        [],
        "invalid",
        dict(base, maturity=[]),
        dict(base, regions=[{}]),
        dict(base, regions=[[]]),
    ):
        result = validate_workflow_request(payload)
        assert not result.valid
        assert result.errors
    assert validate_workflow_request(base).valid


def test_official_product_catalog_is_unique_and_source_backed():
    global_snapshot = json.loads(
        (CORE_ROOT / "adobe_global_product_catalog.json").read_text(encoding="utf-8")
    )
    expected_names = tuple(entry["name"] for entry in global_snapshot["entries"])
    assert len(PRODUCT_NAMES) == global_snapshot["listed_name_count"] == 99
    assert len(set(PRODUCT_NAMES)) == len(PRODUCT_NAMES)
    assert PRODUCT_NAMES == expected_names
    assert all(item["source_url"] == global_snapshot["source_url"] for item in get_product_catalog())
    assert all(
        item["catalogue_snapshot_date"] == global_snapshot["retrieved_on"]
        for item in get_product_catalog()
    )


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
    assert not is_allowed_official_url(
        "https://user:password@www.adobe.com/products/catalog.html", registry
    )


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
            item["classification"]
            in {"PRODUCT", "PRODUCT_FAMILY", "PRODUCT_SERVICE", "PRODUCT_MAINTENANCE_MODE"}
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
        assert all((package_root / name).is_dir() for name in manifest["directories"]), package_root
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
    from backend.core.global_ecosystem.global_core_ecosystem.adobe_core_ecosystem.adobe_xd_core_ecosystem.service import (
        adobe_xd_core_status,
    )

    status = adobe_xd_core_status()
    assert status["product_lifecycle_status"] == "MAINTENANCE_MODE"
    assert status["live_connection_verified"] is False


def test_alias_registry_contains_exactly_19_consolidated_aliases():
    registry = load_product_alias_registry()
    assert registry["alias_count"] == 19
    assert len(registry["aliases"]) == 19
    assert validate_product_alias_registry() == []


def test_each_alias_has_an_existing_canonical_target_directory():
    registry = load_product_alias_registry()
    for record in registry["aliases"]:
        for target in record["canonical_target_directories"]:
            assert (CORE_ROOT / target).is_dir(), (record["alias_directory"], target)


def test_elements_2027_product_is_not_confused_with_its_bundle_alias():
    assert (CORE_ROOT / "adobe_photoshop_elements_2027_core_ecosystem").is_dir()
    bundle = get_product_alias("adobe_photoshop_elements_and_premiere_elements_2027_core_ecosystem")
    assert bundle is not None
    assert set(bundle["canonical_target_directories"]) == {
        "adobe_photoshop_elements_2027_core_ecosystem",
        "adobe_premiere_elements_2027_core_ecosystem",
    }


class AdobeOfficialSourceRegistryTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(validate_source_registry(), [])

    def test_accepts_first_party_adobe_https(self):
        self.assertTrue(is_allowed_official_url("https://developer.adobe.com/"))

    def test_rejects_github_as_authority(self):
        self.assertFalse(is_allowed_official_url("https://github.com/adobe/"))

    def test_rejects_non_https_and_lookalike_hosts(self):
        self.assertFalse(is_allowed_official_url("http://developer.adobe.com/"))
        self.assertFalse(is_allowed_official_url("https://developer.adobe.com.example.net/"))


REPORT = CORE_ROOT / "ADOBE_CORE_PACKAGE_RECONCILIATION.json"


def test_all_71_product_folders_resolve_their_own_python_record():
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    entries = report["unmapped_scaffolds"]
    assert len(entries) == 71
    for entry in entries:
        package = CORE_ROOT / entry["package_directory"]
        manager_path = package / "manager.py"
        assert manager_path.is_file()
        spec = importlib.util.spec_from_file_location(
            "adobe_" + entry["package_directory"], manager_path
        )
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        manager = module.get_manager()
        metadata = manager.get_metadata()
        readiness = manager.get_readiness()
        assert metadata["package_directory"] == entry["package_directory"]
        assert metadata["matched_official_name"] == entry["matched_official_name"]
        assert metadata["implementation"]["status"] == "METADATA_ADAPTER_ONLY"
        assert metadata["live_connection_verified"] is False
        assert readiness["status"] == "DISCOVERY_ONLY"
        assert readiness["integration_ready"] is False


def test_all_71_product_folders_have_php_managers():
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    for entry in report["unmapped_scaffolds"]:
        assert (CORE_ROOT / entry["package_directory"] / "manager.php").is_file()


class ContractTests(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(PRODUCT_ID, "creative_cloud")
        self.assertTrue(PRODUCT_NAME)

    def test_manifest_contract(self):
        data = json.loads(
            (CORE_ROOT / "adobe_creative_cloud_core_ecosystem" / "ecosystem_manifest.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(data["product_id"], PRODUCT_ID)
        self.assertEqual(data["product_name"], PRODUCT_NAME)
        self.assertFalse(data["live_connection_verified"])

    def test_not_live_by_default(self):
        self.assertFalse(LIVE_CONNECTION_ENABLED)


def test_product_descriptors_match_their_catalog_keys():
    from importlib import import_module

    from backend.global_ecosystem.adobe_ecosystem.catalog import get_product
    from backend.global_ecosystem.adobe_ecosystem.model import AdobeCapability
    from backend.global_ecosystem.adobe_ecosystem.registry import (
        AdobeCapabilityRegistry,
    )

    keys = (
        "acrobat_pdf",
        "adobe_express",
        "adobe_fonts",
        "after_effects",
        "creative_cloud",
        "illustrator",
        "indesign",
        "lightroom",
        "photoshop",
        "premiere_pro",
    )
    registry = AdobeCapabilityRegistry()
    for key in keys:
        package = f"adobe_{key.removeprefix('adobe_')}_ecosystem"
        module = import_module(f"backend.global_ecosystem.adobe_ecosystem.{package}.service")
        info = module.get_capabilities()
        assert info["product"] == get_product(key)["key"]
        assert info["integration_status"] == "catalog_only"
        registry.register(AdobeCapability(key, info["description"]))
        assert registry.get(key.upper()).key == key
    assert len(registry.list_all()) == len(keys)
