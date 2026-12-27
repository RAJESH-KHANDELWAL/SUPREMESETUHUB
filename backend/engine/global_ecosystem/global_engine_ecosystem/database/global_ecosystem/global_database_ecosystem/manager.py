"""Backend Engine orchestration boundary for the Global Database Ecosystem.

Canonical persistence remains in backend.database. This manager discovers and
coordinates provider adapters owned by the DATABASE layer; it does not open
connections, run migrations, or store credentials.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from backend.database.global_ecosystem.global_database_ecosystem.manager import (
    GlobalDatabaseEcosystemManager,
)
from backend.database.global_ecosystem.global_database_ecosystem.registry import (
    GlobalDatabaseEcosystemRegistry,
)


class DatabaseEngineEcosystemManager:
    NAME = "BACKEND ENGINE DATABASE GLOBAL ECOSYSTEM"
    VERSION = "1.1.0"
    ECOSYSTEM_ID = "GLOBAL-ENGINE-DATABASE-ECOSYSTEM"

    def __init__(self) -> None:
        self.root = Path(__file__).resolve().parent
        self.domain_root = self.root.parents[1]
        self._database_ecosystem = GlobalDatabaseEcosystemManager()

    @staticmethod
    def _timestamp() -> str:
        return datetime.now(timezone.utc).isoformat()

    def provider_catalog(self) -> dict[str, Any]:
        """Discover DATABASE-owned provider adapters without connecting."""
        providers = self._database_ecosystem.list_providers()
        return {
            "success": True,
            "owner": "backend.database.global_ecosystem.global_database_ecosystem",
            "count": len(providers),
            "providers": providers,
            "connection_attempted": False,
        }

    def get_provider(self, provider_id: str):
        """Resolve an adapter by stable ID; this does not establish a connection."""
        return GlobalDatabaseEcosystemRegistry.get_provider(provider_id)

    def resolve_provider(self, provider_id: str) -> dict[str, Any]:
        """Return a safe provider resolution record for Engine orchestration."""
        try:
            adapter = self.get_provider(provider_id)
            descriptor = adapter.describe()
        except (KeyError, AttributeError, TypeError) as exc:
            return {
                "success": False,
                "provider_id": str(provider_id),
                "status": "PROVIDER_NOT_FOUND",
                "message": str(exc),
                "execution_started": False,
            }
        return {
            "success": True,
            "provider_id": descriptor.get("provider_id", provider_id),
            "provider": descriptor,
            "status": "RESOLVED_NOT_CONNECTED",
            "execution_started": False,
            "connection_attempted": False,
        }

    def status(self) -> dict[str, Any]:
        """Report contract and provider-discovery readiness, not live DB health."""
        manifest_path = self.domain_root / "module.json"
        canonical_database = self.root.parents[5] / "database"
        required = {
            "module_manifest": manifest_path.is_file(),
            "canonical_database_engine": (canonical_database / "engine.py").is_file(),
            "canonical_database_service": (canonical_database / "service.py").is_file(),
        }
        ecosystem = self._database_ecosystem.status()
        providers = self.provider_catalog()
        contract_valid = all(required.values()) and ecosystem.get("success", False)
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem_id": self.ECOSYSTEM_ID,
            "status": "ORCHESTRATION_READY" if contract_valid else "INCOMPLETE",
            "layer": "backend_engine",
            "component": "database",
            "checks": required,
            "database_ecosystem": ecosystem,
            "provider_count": providers["count"],
            "provider_discovery": "AVAILABLE" if providers["success"] else "UNAVAILABLE",
            "canonical_database_path": "backend/database/",
            "implementation_operations_enabled": False,
            "connection_attempted": False,
            "timestamp": self._timestamp(),
        }

    def health(self) -> dict[str, Any]:
        """Structural health only; never imply provider connectivity."""
        status = self.status()
        healthy = status["status"] == "ORCHESTRATION_READY"
        return {
            "name": self.NAME,
            "ecosystem_id": self.ECOSYSTEM_ID,
            "status": "STRUCTURALLY_HEALTHY" if healthy else "DEGRADED",
            "healthy": healthy,
            "provider_count": status["provider_count"],
            "provider_connections_verified": False,
            "database_persistence_verified": False,
            "checks": status["checks"],
            "timestamp": self._timestamp(),
        }


def get_manager() -> DatabaseEngineEcosystemManager:
    return DatabaseEngineEcosystemManager()


__all__ = ["DatabaseEngineEcosystemManager", "get_manager"]
