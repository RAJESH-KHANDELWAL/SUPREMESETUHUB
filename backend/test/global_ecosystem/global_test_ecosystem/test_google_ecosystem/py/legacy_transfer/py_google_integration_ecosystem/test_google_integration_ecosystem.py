"""Tests for the offline-first Google integration readiness service."""
from backend.integration.global_ecosystem.global_integration_ecosystem.google_integration_ecosystem.service import GoogleIntegrationEcosystem


def test_integration_metadata_lists_supported_google_capabilities():
    metadata = GoogleIntegrationEcosystem().metadata()
    assert metadata["name"] == "GOOGLE INTEGRATION ECOSYSTEM"
    assert "GMAIL" in metadata["capabilities"]
    assert "GOOGLE_DRIVE" in metadata["capabilities"]
    assert metadata["live_connection_verified"] is False


def test_integration_readiness_never_exposes_secret_values():
    readiness = GoogleIntegrationEcosystem().readiness()
    assert readiness["status"] in {"CONFIGURED_NOT_VERIFIED", "NEEDS_CONFIGURATION"}
    assert readiness["secret_values_exposed"] is False
    assert readiness["live_connection_verified"] is False
