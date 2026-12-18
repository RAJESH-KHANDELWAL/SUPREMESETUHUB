"""Root manager for the Google Storage Ecosystem.

Coordinates application-owned storage adapters and explicitly distinguishes
local project storage from Google-managed cloud storage products.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .local_store import LocalJSONStore


class GoogleStorageEcosystemManager:
    NAME = "GOOGLE STORAGE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem"

    def __init__(self, root: str | Path) -> None:
        self.store = LocalJSONStore(root)

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": "STORAGE",
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "adapter": "LocalJSONStore",
            "provider_cloud_connection_verified": False,
        }

    def put(self, namespace: str, key: str, value: dict[str, Any]) -> dict[str, Any]:
        return self.store.put(namespace, key, value)

    def get(self, namespace: str, key: str) -> dict[str, Any] | None:
        return self.store.get(namespace, key)

    def delete(self, namespace: str, key: str) -> bool:
        return self.store.delete(namespace, key)

    def list_keys(self, namespace: str) -> list[str]:
        return self.store.list_keys(namespace)


def get_manager(root: str | Path) -> GoogleStorageEcosystemManager:
    return GoogleStorageEcosystemManager(root)


__all__ = ["GoogleStorageEcosystemManager", "get_manager"]
