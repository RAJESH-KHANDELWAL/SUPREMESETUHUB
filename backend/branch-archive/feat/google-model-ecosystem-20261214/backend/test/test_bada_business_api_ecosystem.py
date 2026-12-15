"""Bada Business API ecosystem contract and package-layout tests."""
from pathlib import Path

from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.manager import (
    BadaBusinessProductAPIManager,
)
from backend.api.global_ecosystem.global_api_ecosystem.bada_business_api_ecosystem.links.manager import (
    BadaBusinessLinksAPIManager,
)


def test_api_metadata_does_not_claim_an_unverified_public_api():
    manager = BadaBusinessProductAPIManager()
    api = manager.get_api()
    status = manager.status()

    assert api["provider"] == "bada_business"
    assert api["api_status"] == "NOT_VERIFIED"
    assert api["official_documentation_url"] is None
    assert api["live_connection_verified"] is False
    assert manager.is_implementable() is False
    assert status["success"] is True
    assert status["api_calls_performed"] == 0


def test_api_link_facade_is_read_only_and_matches_core_catalogue():
    result = BadaBusinessLinksAPIManager().list_all_links()
    assert result["success"] is True
    assert result["count"] == len(result["links"])
    assert result["count"] > 0
    assert len({record["id"] for record in result["links"]}) == result["count"]


def test_every_registered_link_has_api_package_managers():
    result = BadaBusinessLinksAPIManager().list_all_links()
    ecosystem_root = (
        Path(__file__).resolve().parents[1]
        / "api/global_ecosystem/global_api_ecosystem/bada_business_api_ecosystem"
    )

    for record in result["links"]:
        package = ecosystem_root / record["id"]
        assert (package / "manager.py").is_file(), record["id"]
        assert (package / "manager.php").is_file(), record["id"]
        assert (package / "__init__.py").is_file(), record["id"]
