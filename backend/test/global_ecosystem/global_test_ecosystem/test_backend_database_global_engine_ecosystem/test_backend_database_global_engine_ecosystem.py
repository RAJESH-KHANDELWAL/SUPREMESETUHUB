"""Contract tests for the DATABASE-owned Engine integration boundary."""
from __future__ import annotations

from backend.database.global_ecosystem.global_database_ecosystem.engine.global_ecosystem.global_engine_ecosystem.manager import (
    DatabaseEngineGlobalEcosystemManager,
)


def test_status_reports_engine_database_integration() -> None:
    result = DatabaseEngineGlobalEcosystemManager().status()
    assert result["ecosystem_id"] == "GLOBAL-DATABASE-ENGINE-ECOSYSTEM"
    assert result["status"] == "INTEGRATION_READY"
    assert all(result["checks"].values())
    assert result["execution_started"] is False
    assert result["connection_attempted"] is False


def test_health_is_structural_only() -> None:
    result = DatabaseEngineGlobalEcosystemManager().health()
    assert result["status"] == "STRUCTURALLY_HEALTHY"
    assert result["healthy"] is True
    assert result["runtime_execution_verified"] is False
    assert result["database_connectivity_verified"] is False


def test_engine_database_manager_is_exposed() -> None:
    manager = DatabaseEngineGlobalEcosystemManager().get_engine_database_manager()
    assert manager.__class__.__name__ == "DatabaseEngineEcosystemManager"
