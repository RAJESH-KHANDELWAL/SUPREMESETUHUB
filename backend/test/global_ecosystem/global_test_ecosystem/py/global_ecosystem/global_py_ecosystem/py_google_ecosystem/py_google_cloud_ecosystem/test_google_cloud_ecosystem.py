"""Cross-layer regression checks for the Google CLOUD catalogue."""
from backend.cloud.global_ecosystem.global_cloud_ecosystem.google_cloud_ecosystem.manager import GoogleCloudEcosystemManager

def test_cloud_catalogue_counts_and_read_only_safety():
    manager = GoogleCloudEcosystemManager()
    status = manager.status()
    diagnostics = manager.diagnostics()
    assert status["layer"] == "CLOUD"
    assert status["product_count"] == status["normalized_index_count"] == 188
    assert status["category_count"] == 14
    assert status["live_connection_verified"] is False
    assert status["credentials_configured"] is False
    assert status["resources_provisioned"] is False
    assert status["provisioning_enabled"] is False
    assert diagnostics["status"] == "ok"
    assert diagnostics["category_directories_missing"] == []
    assert diagnostics["product_records_missing"] == []
