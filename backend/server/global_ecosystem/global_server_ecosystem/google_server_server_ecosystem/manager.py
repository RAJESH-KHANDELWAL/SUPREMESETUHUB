"""Provider-level Google SERVER metadata manager; no provisioning occurs."""
from __future__ import annotations

from typing import Any

from .server import describe_server_provider


class GoogleServerManager:
    NAME = "GOOGLE SERVER ECOSYSTEM"
    ROOT_PATH = "backend/server/global_ecosystem/global_server_ecosystem/google_server_server_ecosystem"

    def status(self) -> dict[str, Any]:
        return {
            **describe_server_provider(),
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "provisioning_enabled": False,
            "live_server_connection_verified": False,
        }


def get_manager() -> GoogleServerManager:
    return GoogleServerManager()


__all__ = ["GoogleServerManager", "get_manager"]
