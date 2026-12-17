"""Bada Business CORE ecosystem contract and package-layout tests."""
from pathlib import Path

from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.manager import (
    BadaBusinessProductCoreManager,
)
from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.links.manager import (
    BadaBusinessLinksCoreManager,
)


def test_core_product_metadata_is_read_only_and_registered():
    manager = BadaBusinessProductCoreManager()
    product = manager.get_product()
    status = manager.status()
    capabilities = manager.capabilities()

    assert product["provider"] == "bada_business"
    assert product["core_folder"] == "bada_business_core_ecosystem"
    assert product["live_connection_verified"] is False
    assert status["success"] is True
    assert "read_link_catalog" in capabilities["declared"]


def test_core_link_catalogue_is_nonempty_unique_and_self_consistent():
    result = BadaBusinessLinksCoreManager().list_all_links()
    ids = [record["id"] for record in result["links"]]

    assert result["success"] is True
    assert result["count"] == len(result["links"])
    assert result["count"] > 0
    assert len(ids) == len(set(ids))


def test_every_registered_link_has_core_package_managers():
    result = BadaBusinessLinksCoreManager().list_all_links()
    ecosystem_root = (
        Path(__file__).resolve().parents[1]
        / "core/global_ecosystem/global_core_ecosystem/bada_business_core_ecosystem"
    )

    for record in result["links"]:
        package = ecosystem_root / record["id"]
        assert (package / "manager.py").is_file(), record["id"]
        assert (package / "manager.php").is_file(), record["id"]
        assert (package / "__init__.py").is_file(), record["id"]
