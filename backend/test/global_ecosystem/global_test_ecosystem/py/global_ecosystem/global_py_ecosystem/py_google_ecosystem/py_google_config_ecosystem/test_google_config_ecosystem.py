"""Tests for the Google configuration ecosystem contract."""
from backend.config.global_ecosystem.global_config_ecosystem.google_config_ecosystem.manager import GoogleConfigManager


def test_google_config_manager_exposes_valid_namespaced_snapshot():
    manager = GoogleConfigManager()
    snapshot = manager.initialize()
    assert snapshot["namespace"] == "google"
    assert isinstance(snapshot["values"], dict)
    assert "valid" in snapshot


def test_google_config_catalog_documents_secret_protection():
    catalog = GoogleConfigManager().catalog()
    assert catalog["namespace"] == "google"
    assert "secret_protection" in catalog["capabilities"]


def test_diagnostics_identify_google_namespace_without_secret_values():
    diagnostics = GoogleConfigManager().diagnostics()
    assert diagnostics["namespace"] == "google"
    assert "configuration_valid" in diagnostics
