"""Provider-level Google DATABASE metadata manager; no live DB connection."""
from __future__ import annotations

from typing import Any

from .service import GoogleDatabaseEcosystem


class GoogleDatabaseManager:
    NAME = "GOOGLE DATABASE ECOSYSTEM"
    ROOT_PATH = "backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem"

    def __init__(self) -> None:
        self.provider = GoogleDatabaseEcosystem()

    def status(self) -> dict[str, Any]:
        return {
            **self.provider.describe(),
            "layer": "DATABASE",
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "database_connection_verified": False,
            "query_execution_enabled": False,
            "migrations_enabled": False,
        }


def get_manager() -> GoogleDatabaseManager:
    return GoogleDatabaseManager()


__all__ = ["GoogleDatabaseManager", "get_manager"]
