"""Tests for the offline-first Google Cloud monitoring catalog."""
from backend.monitoring.global_ecosystem.global_monitoring_ecosystem.google_monitoring_ecosystem.service import GoogleMonitoringEcosystem


def test_monitoring_metadata_lists_expected_capabilities():
    metadata = GoogleMonitoringEcosystem().metadata()
    assert metadata["provider"] == "GOOGLE_CLOUD"
    assert "CLOUD_MONITORING_METRICS" in metadata["capabilities"]
    assert metadata["telemetry_collection_enabled"] is False


def test_monitoring_readiness_is_explicitly_unverified_and_secret_free():
    readiness = GoogleMonitoringEcosystem().readiness()
    assert readiness["status"] in {"CONFIGURED_NOT_VERIFIED", "NEEDS_CONFIGURATION"}
    assert readiness["secret_values_exposed"] is False
    assert readiness["live_connection_verified"] is False
