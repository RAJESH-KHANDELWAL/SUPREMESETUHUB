"""Structural and behavior tests for the Adobe Core Ecosystem."""
import json
from pathlib import Path
from .catalog import get_adobe_core_catalog
from .domain_catalog import adobe_domain_summary, list_adobe_domain_inventory
from .domain_runtime import AdobeCoreDomainManager
from .manager import get_manager
from .adobe_provider_governance_core_ecosystem import get_manager as get_provider_governance_manager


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
    api_root = Path(__file__).resolve().parents[3] / "api" / "global_ecosystem" / "global_api_ecosystem" / "adobe_api_ecosystem"
    for product_key, families in expected.items():
        item = by_key[product_key]
        if isinstance(families, str):
            families = (families,)
        expected_refs = [f"backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/{family}" for family in families]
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
    package_dir = Path(__file__).resolve().parent
    global_catalog = json.loads((package_dir / "adobe_global_product_catalog.json").read_text(encoding="utf-8"))
    business_catalog = json.loads((package_dir / "adobe_for_business_product_catalog.json").read_text(encoding="utf-8"))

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
        entry for entry in business_catalog["entries"]
        if entry["record_type"] == "partner_listing_not_adobe_owned"
    ]
    assert [entry["name"] for entry in partner_entries] == ["Semrush"]
    assert all(entry["api_status"] == "not_assessed" for entry in global_catalog["entries"])
    assert all(entry["api_status"] == "not_assessed" for entry in business_catalog["entries"])


def test_catalog_workflow_validation_handles_malformed_inputs():
    from backend.global_ecosystem.adobe_ecosystem.validators import validate_workflow_request

    base = {"product": "photoshop", "operation": "export"}
    for payload in (None, [], "invalid", dict(base, maturity=[]),
                    dict(base, regions=[{}]), dict(base, regions=[[]])):
        result = validate_workflow_request(payload)
        assert not result.valid
        assert result.errors
    assert validate_workflow_request(base).valid
