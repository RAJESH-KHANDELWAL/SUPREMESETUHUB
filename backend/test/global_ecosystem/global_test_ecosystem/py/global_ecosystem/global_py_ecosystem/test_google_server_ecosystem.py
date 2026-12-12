"""Cross-layer regression checks for the Google SERVER ecosystem."""
from backend.server.global_ecosystem.global_server_ecosystem.google_server_ecosystem.manager import GoogleServerEcosystemManager

def test_server_index_is_complete_and_explicit_about_unverified_mappings():
    manager = GoogleServerEcosystemManager()
    status = manager.status()
    products = manager.list_products()
    assert status["layer"] == "SERVER"
    assert status["product_server_ecosystem_count"] == status["expected_family_count"] == 66
    assert status["product_index_count"] == 66
    assert len(products) == 66
    assert len({item["product_id"] for item in products}) == 66
    assert status["technical_mapping_verified_count"] == 0
    assert status["live_connection_verified"] is False
    assert status["cloud_resources_created"] == 0
    assert status["deployments_performed"] == 0
