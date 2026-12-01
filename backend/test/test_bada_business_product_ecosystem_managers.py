"""Tests for the additive Google-style Bada Business product modules."""
from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.bada_business_core_ecosystem.manager import (
    BadaBusinessProductCoreManager,
)
from backend.api.global_ecosystem.global_api_ecosystem.global_bada_business_api_ecosystem.bada_business_api_ecosystem.manager import (
    BadaBusinessProductAPIManager,
)


def test_core_product_metadata_and_catalogue():
    manager = BadaBusinessProductCoreManager()
    product = manager.get_product()
    status = manager.status()
    capabilities = manager.capabilities()

    assert product["provider"] == "bada_business"
    assert product["core_folder"] == "bada_business_core_ecosystem"
    assert status["success"] is True
    assert status["link_count"] > 0
    assert "read_link_catalog" in capabilities["declared"]
    assert product["live_connection_verified"] is False


def test_api_facade_does_not_claim_unverified_api():
    manager = BadaBusinessProductAPIManager()
    api = manager.get_api()
    status = manager.status()

    assert api["api_status"] == "NOT_VERIFIED"
    assert api["official_documentation_url"] is None
    assert manager.is_implementable() is False
    assert status["api_calls_performed"] == 0
    assert status["link_count"] > 0
