"""Tests for product managers integrated into the existing Bada Business packages."""
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.manager import BadaBusinessProductCoreManager
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.manager import BadaBusinessProductAPIManager

def test_core_product_metadata_and_catalogue():
    manager = BadaBusinessProductCoreManager()
    product, status, capabilities = manager.get_product(), manager.status(), manager.capabilities()
    assert product["provider"] == "bada_business"
    assert product["core_folder"] == "bada_business_core_ecosystem"
    assert status["success"] is True and status["link_count"] > 0
    assert "read_link_catalog" in capabilities["declared"]
    assert product["live_connection_verified"] is False

def test_api_facade_does_not_claim_unverified_api():
    manager = BadaBusinessProductAPIManager()
    api, status = manager.get_api(), manager.status()
    assert api["api_status"] == "NOT_VERIFIED"
    assert api["official_documentation_url"] is None
    assert manager.is_implementable() is False
    assert status["api_calls_performed"] == 0 and status["link_count"] > 0

from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.links.manager import (
    BadaBusinessLinksCoreManager,
)
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.links.manager import (
    BadaBusinessLinksAPIManager,
)


def test_core_links_manager_lists_canonical_links():
    result = BadaBusinessLinksCoreManager().list_links()
    assert result["success"] is True
    assert result["count"] == len(result["links"])
    assert result["count"] > 0


def test_api_links_manager_uses_core_catalogue_without_remote_api_claim():
    manager = BadaBusinessLinksAPIManager()
    result = manager.status()
    assert result["success"] is True
    assert result["api_status"] == "NOT_VERIFIED"
    assert result["api_calls_performed"] == 0
    assert result["link_count"] > 0
    assert manager.is_implementable() is False

from pathlib import Path
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.links.manager import BadaBusinessLinksCoreManager
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.links.manager import BadaBusinessLinksAPIManager

def test_every_registered_bada_business_link_has_core_and_api_managers():
    core = BadaBusinessLinksCoreManager().list_all_links()
    api = BadaBusinessLinksAPIManager().list_all_links()
    assert core["success"] is True and core["count"] == 43
    assert api["success"] is True and api["count"] == 43
    root = Path(__file__).resolve().parents[1]
    core_root = root / "core/global_ecosystem/global_core_ecosystem/bada_business_core_ecosystem/links"
    api_root = root / "api/global_ecosystem/global_api_ecosystem/bada_business_api_ecosystem/links"
    for record in core["links"]:
        link_id = record["id"]
        for base in (core_root, api_root):
            folder = base / link_id
            assert (folder / "manager.py").is_file()
            assert (folder / "manager.php").is_file()
            assert (folder / "__init__.py").is_file()
