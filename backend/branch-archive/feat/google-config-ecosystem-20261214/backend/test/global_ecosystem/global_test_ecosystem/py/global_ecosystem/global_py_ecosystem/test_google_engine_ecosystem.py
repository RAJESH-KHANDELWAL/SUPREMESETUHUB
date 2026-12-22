"""Python regression tests for the Google Engine ecosystem manager."""
from backend.engine.global_ecosystem.global_engine_ecosystem.google_engine_ecosystem.manager import get_manager


def test_google_engine_manager_reports_engine_layer():
    status = get_manager().status()
    assert status["provider"] == "Google"
    assert status["layer"] == "ENGINE"
    assert status["ecosystem"] == "GOOGLE ENGINE ECOSYSTEM"
    assert status["remote_workloads_executed"] == 0


def test_google_engine_child_catalog_is_google_scoped():
    result = get_manager().list_child_ecosystems()
    assert result["provider"] == "Google"
    assert result["count"] == len(result["children"])
    assert result["count"] > 0


def test_google_engine_registry_round_trip():
    manager = get_manager()
    manager.register("test-google-engine", {"ready": True})
    assert manager.get("test-google-engine") == {"ready": True}
