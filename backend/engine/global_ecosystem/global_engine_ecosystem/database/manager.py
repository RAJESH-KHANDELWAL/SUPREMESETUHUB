"""Backend Engine database domain manager and ecosystem entry point."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .global_ecosystem.global_database_ecosystem.manager import (
    DatabaseEngineEcosystemManager,
)


class DatabaseEngineManager:
    NAME = "BACKEND DATABASE ENGINE"
    VERSION = "1.1.0"
    COMPONENT_KEY = "database"

    def __init__(self) -> None:
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()
        self.ecosystem = DatabaseEngineEcosystemManager()

    def _find_repository_root(self) -> Path:
        for parent in self.domain_root.parents:
            if (parent / "backend/database/__init__.py").is_file():
                return parent
        raise RuntimeError("Repository root for Backend Engine Database could not be located")

    def provider_catalog(self) -> dict[str, Any]:
        return self.ecosystem.provider_catalog()

    def resolve_provider(self, provider_id: str) -> dict[str, Any]:
        return self.ecosystem.resolve_provider(provider_id)

    def health(self) -> dict[str, Any]:
        return self.ecosystem.health()

    def status(self) -> dict[str, Any]:
        manifest_path = self.domain_root / "module.json"
        canonical_database = self.repository_root / "backend/database"
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            valid = (
                manifest.get("module_id") == self.COMPONENT_KEY
                and manifest.get("layer") == "backend_engine"
                and manifest.get("scope") == "backend"
                and bool(manifest.get("responsibilities"))
                and bool(manifest.get("ownership_rules"))
                and isinstance(manifest.get("safety"), dict)
                and (canonical_database / "engine.py").is_file()
                and (canonical_database / "service.py").is_file()
            )
        except (OSError, json.JSONDecodeError):
            manifest, valid = {}, False
        ecosystem_status = self.ecosystem.status()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend_engine",
            "component": self.COMPONENT_KEY,
            "canonical_database_path": "backend/database/",
            "implementation_operations_enabled": False,
            "implementation_status": "PROVIDER_ORCHESTRATION_DISCOVERY_ONLY",
            "ecosystem": ecosystem_status,
            "provider_count": ecosystem_status.get("provider_count", 0),
        }


def get_manager() -> DatabaseEngineManager:
    return DatabaseEngineManager()


__all__ = ["DatabaseEngineManager", "get_manager"]
