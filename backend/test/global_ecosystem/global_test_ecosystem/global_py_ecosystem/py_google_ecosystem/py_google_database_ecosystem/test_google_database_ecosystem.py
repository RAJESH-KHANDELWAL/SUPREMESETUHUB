"""Tests for the canonical Google database package manager."""
from backend.database.global_ecosystem.global_database_ecosystem.google_database_ecosystem.manager import status


def test_database_manager_identifies_google_database_layer():
    result = status()
    assert result["provider"] == "Google"
    assert result["layer"] == "DATABASE"
    assert result["manager_pair_present"] is True


def test_database_catalog_keeps_live_connection_unverified():
    result = status()
    assert result["official_data_directory_present"] is True
    assert result["live_connection_verified"] is False
    assert result["private_google_internal_details_claimed"] is False


def test_database_namespaces_are_google_database_packages():
    result = status()
    assert result["product_namespace_directory_count"] > 0
    assert all(name.startswith("google_") and name.endswith("_database_ecosystem") for name in result["sample_namespaces"])
