from backend.core.global_ecosystem.global_core_ecosystem.global_hotspot_core_ecosystem.catalog import get_catalog


def test_catalog_identity_and_capabilities():
    catalog = get_catalog()
    assert catalog["ecosystem_id"] == "core.global_hotspot"
    assert catalog["name"] == "Global Hotspot Core Ecosystem"
    assert catalog["live_integration_verified"] is False
    assert "lifecycle" in catalog["capabilities"]
