"""Python regression tests for the independent Google Storage ecosystem."""
from backend.storage.global_ecosystem.global_storage_ecosystem.manager import GlobalStorageEcosystemManager


def test_google_storage_manager_initializes_independent_storage_catalog():
    manager = GlobalStorageEcosystemManager()
    status = manager.status()
    assert status["success"] is True
    assert status["ecosystem_id"] == "GLOBAL-STORAGE-ECOSYSTEM"
    assert status["layer"] == "STORAGE"
    assert status["count"] > 0


def test_google_storage_health_does_not_claim_live_provider_connections():
    health = GlobalStorageEcosystemManager().health()
    assert health["registry_available"] is True
    assert health["provider_connections_verified"] is False


def test_google_storage_tree_and_connection_map_are_consistent():
    manager = GlobalStorageEcosystemManager()
    tree = manager.tree()
    connection_map = manager.connection_map()
    assert tree["success"] is True
    assert tree["tree"]["ecosystem_id"] == "GLOBAL-STORAGE-ECOSYSTEM"
    assert connection_map["node_count"] >= 1
    assert connection_map["edge_count"] == connection_map["node_count"] - 1
