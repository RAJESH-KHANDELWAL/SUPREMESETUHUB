"""Engine Global Ecosystem boundary owned by the DATABASE ecosystem.

This package exposes the Engine-facing coordination contract for database
services. Persistence, provider catalogs, and provider adapters remain owned
by backend.database.global_ecosystem.global_database_ecosystem.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class DatabaseEngineGlobalEcosystemManager:
    NAME = "DATABASE ENGINE GLOBAL ECOSYSTEM"
    ECOSYSTEM_ID = "GLOBAL-DATABASE-ENGINE-ECOSYSTEM"
    VERSION = "1.0.0"

    def __init__(self) -> None:
        self.root = Path(__file__).resolve().parent
        self.database_ecosystem_root = self.root.parents[2]
        self.backend_root = self.root.parents[6]

    @staticmethod
    def _timestamp() -> str:
        return datetime.now(timezone.utc).isoformat()

    def status(self) -> dict[str, Any]:
        """Check the Engine integration contract without executing operations."""
        engine_database_root = (
            self.backend_root / "engine" / "global_ecosystem"
            / "global_engine_ecosystem" / "database" / "global_ecosystem"
            / "global_database_ecosystem"
        )
        checks = {
            "database_ecosystem_package": (self.database_ecosystem_root / "__init__.py").is_file(),
            "engine_database_ecosystem_package": (engine_database_root / "__init__.py").is_file(),
            "engine_database_manager": (engine_database_root / "manager.py").is_file(),
        }
        ready = all(checks.values())
        return {
            "name": self.NAME, "ecosystem_id": self.ECOSYSTEM_ID,
            "version": self.VERSION,
            "status": "INTEGRATION_READY" if ready else "INCOMPLETE",
            "checks": checks, "database_ownership": "backend.database",
            "engine_ownership": "backend.engine", "execution_started": False,
            "connection_attempted": False, "timestamp": self._timestamp(),
        }

    def health(self) -> dict[str, Any]:
        result = self.status()
        healthy = result["status"] == "INTEGRATION_READY"
        return {
            "name": self.NAME, "ecosystem_id": self.ECOSYSTEM_ID,
            "status": "STRUCTURALLY_HEALTHY" if healthy else "DEGRADED",
            "healthy": healthy, "checks": result["checks"],
            "runtime_execution_verified": False,
            "database_connectivity_verified": False, "timestamp": self._timestamp(),
        }

    def get_engine_database_manager(self):
        """Lazily expose the Engine-owned database orchestration manager."""
        from backend.engine.global_ecosystem.global_engine_ecosystem.database.global_ecosystem.global_database_ecosystem.manager import DatabaseEngineEcosystemManager
        return DatabaseEngineEcosystemManager()


def get_manager() -> DatabaseEngineGlobalEcosystemManager:
    return DatabaseEngineGlobalEcosystemManager()


__all__ = ["DatabaseEngineGlobalEcosystemManager", "get_manager"]
