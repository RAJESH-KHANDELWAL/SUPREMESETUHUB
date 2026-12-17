"""Tests for Bada Business CORE/API link manager parity."""
from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.manager import (
    get_link_catalog as core_catalog,
    validate_link_catalog as core_validate,
)
from backend.api.global_ecosystem.global_api_ecosystem.global_bada_business_api_ecosystem.manager import (
    get_link_catalog as api_catalog,
    validate_link_catalog as api_validate,
)

def test_core_and_api_expose_same_canonical_links():
    core = core_catalog()
    api = api_catalog()
    assert core["link_count"] == api["link_count"]
    assert [x["id"] for x in core["links"]] == [x["id"] for x in api["links"]]

def test_link_registry_has_unique_ids_and_https_urls():
    result = core_validate()
    assert result["success"] is True
    assert result["invalid_link_ids"] == []
    assert result["duplicate_ids"] == []

def test_closed_lfp_is_not_marked_active():
    catalog = core_catalog()
    lfp = next(item for item in catalog["links"] if item["id"] == "lfp_digital_ref")
    assert lfp["verification_status"] == "owner_declared_closed"
