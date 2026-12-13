"""Root manager for the Google Storage Ecosystem.

Local JSON records and file objects are application-owned storage. This manager
does not connect to Google Drive, Google Cloud Storage or another Google service.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from .local_store import LocalJSONStore
from .object_store.file_object_store import FileObjectStore


class GoogleStorageEcosystemManager:
    NAME = "GOOGLE STORAGE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem"

    def __init__(self, root: str | Path) -> None:
        root_path = Path(root)
        self.store = LocalJSONStore(root_path)
        self.object_store = FileObjectStore(root_path / "objects")

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": "STORAGE",
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "adapter": "LocalJSONStore",
            "provider_cloud_connection_verified": False,
            "official_catalog_snapshots": "AVAILABLE_LOCAL_METADATA_STORAGE",
        }

    def put(self, namespace: str, key: str, value: dict[str, Any]) -> dict[str, Any]:
        return self.store.put(namespace, key, value)

    def get(self, namespace: str, key: str) -> dict[str, Any] | None:
        return self.store.get(namespace, key)

    def delete(self, namespace: str, key: str) -> bool:
        return self.store.delete(namespace, key)

    def list_keys(self, namespace: str) -> list[str]:
        return self.store.list_keys(namespace)

    def put_object(self, key: str, content: bytes) -> dict[str, str | int]:
        return self.object_store.put_bytes(key, content)

    def get_object(self, key: str) -> bytes | None:
        return self.object_store.get_bytes(key)

    def delete_object(self, key: str) -> bool:
        return self.object_store.delete(key)

    def list_object_keys(self) -> list[str]:
        return self.object_store.list_keys()

    def save_official_catalog_snapshot(
        self, snapshot_id: str, snapshot: dict[str, Any]
    ) -> dict[str, Any]:
        from .official_catalog.manager import GoogleOfficialCatalogRepository
        return GoogleOfficialCatalogRepository(self.store).save(snapshot_id, snapshot)


def get_manager(root: str | Path) -> GoogleStorageEcosystemManager:
    return GoogleStorageEcosystemManager(root)


__all__ = ["GoogleStorageEcosystemManager", "get_manager"]
