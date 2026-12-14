from pathlib import Path
import sys

CORE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = CORE_ROOT.parents[4]
CORE_PACKAGE_ROOT = CORE_ROOT.parents[1]
API_ROOT = REPO_ROOT / "backend" / "api" / "global_ecosystem" / "global_api_ecosystem" / "adobe_api_ecosystem"
sys.path.insert(0, str(CORE_PACKAGE_ROOT))
sys.path.insert(0, str(API_ROOT))

from global_core_ecosystem.adobe_core_ecosystem.official_product_catalog import PRODUCT_NAMES, get_catalog as get_product_catalog
from global_core_ecosystem.adobe_core_ecosystem.official_api_reference_catalog import API_NAMES, get_catalog as get_api_catalog
from global_core_ecosystem.adobe_core_ecosystem.domain_catalog import list_adobe_domain_inventory
from global_core_ecosystem.adobe_core_ecosystem.domain_runtime import AdobeCoreDomainManager


def test_official_product_catalog_is_unique_and_source_backed():
    assert len(PRODUCT_NAMES) == 100
    assert len(set(PRODUCT_NAMES)) == len(PRODUCT_NAMES)
    assert all(item["source_url"] == "https://www.adobe.com/products/catalog.html" for item in get_product_catalog())


def test_experience_platform_api_reference_catalog_is_unique():
    assert len(API_NAMES) == 26
    assert len(set(API_NAMES)) == len(API_NAMES)
    assert all(item["api_status"] == "OFFICIAL_REFERENCE_LISTED" for item in get_api_catalog())
    assert all(item["live_connection_verified"] is False for item in get_api_catalog())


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
