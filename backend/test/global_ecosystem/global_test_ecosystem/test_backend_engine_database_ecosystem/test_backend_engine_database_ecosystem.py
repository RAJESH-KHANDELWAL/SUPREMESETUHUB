"""Contract tests for the Backend Engine Database domain manager."""
from __future__ import annotations

from backend.engine.global_ecosystem.global_engine_ecosystem.database.manager import (
    DatabaseEngineManager,
)


def test_domain_manager_reports_valid_database_orchestration_contract() -> None:
    result = DatabaseEngineManager().status()

    assert result["name"] == "BACKEND DATABASE ENGINE"
    assert result["layer"] == "backend_engine"
    assert result["component"] == "database"
    assert result["canonical_database_path"] == "backend/database/"
    assert result["status"] == "CONTRACT_VALIDATED"
    assert result["implementation_operations_enabled"] is False


def test_domain_manager_exposes_provider_orchestration_without_connections() -> None:
    manager = DatabaseEngineManager()
    catalog = manager.provider_catalog()

    assert catalog["success"] is True
    assert catalog["count"] >= 1
    assert catalog["connection_attempted"] is False


def test_domain_manager_health_does_not_claim_live_database_connectivity() -> None:
    result = DatabaseEngineManager().health()

    assert result["status"] in {"STRUCTURALLY_HEALTHY", "DEGRADED"}
    assert result["provider_connections_verified"] is False
    assert result["database_persistence_verified"] is False
