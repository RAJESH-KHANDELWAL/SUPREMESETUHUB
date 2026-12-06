from backend.engine.global_ecosystem.global_engine_ecosystem import EngineManager
from backend.engine.global_ecosystem.global_engine_ecosystem.provider_hierarchy import ENGINE_LAYERS, get_provider_hierarchy


def test_engine_hierarchy_has_unique_named_layers():
    assert len(ENGINE_LAYERS) >= 8
    assert len(ENGINE_LAYERS) == len(set(ENGINE_LAYERS))
    assert all(isinstance(layer, str) and layer.strip() for layer in ENGINE_LAYERS)


def test_engine_manager_reports_foundation_without_claiming_live_execution():
    status = EngineManager().get_status()
    assert status["ecosystem_id"] == "GLOBAL-ENGINE-ECOSYSTEM"
    assert status["status"] == "FOUNDATION_ONLY"
    assert status["live_connections_verified"] is False
    assert status["execution_enabled"] is False


def test_provider_hierarchy_is_defensive_and_explicit_about_empty_registry():
    hierarchy = get_provider_hierarchy()
    assert hierarchy["provider_count"] == 0
    assert hierarchy["providers"] == []
    hierarchy["layers"].append("mutated")
    assert "mutated" not in get_provider_hierarchy()["layers"]


def test_provider_registry_validation_passes_for_empty_verified_registry():
    assert EngineManager().validate_provider_registry() == {"valid": True, "errors": [], "provider_count": 0}
