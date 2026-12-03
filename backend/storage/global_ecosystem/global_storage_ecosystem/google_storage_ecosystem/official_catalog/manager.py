"""Persistence facade for source-attributed Google catalog snapshots."""
from __future__ import annotations
from typing import Any

class GoogleOfficialCatalogRepository:
    PROVIDER = "GOOGLE"
    NAMESPACE = "google_official_catalog"

    def __init__(self, store: Any) -> None:
        for method in ("put", "get", "list_keys"):
            if not callable(getattr(store, method, None)):
                raise TypeError("STORE_MUST_IMPLEMENT_PUT_GET_LIST_KEYS")
        self.store = store

    def save(self, snapshot_id: str, snapshot: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(snapshot, dict):
            raise TypeError("SNAPSHOT_MUST_BE_AN_OBJECT")
        if snapshot.get("provider") != self.PROVIDER:
            raise ValueError("SNAPSHOT_PROVIDER_MUST_BE_GOOGLE")
        if not isinstance(snapshot.get("sources"), list):
            raise ValueError("SNAPSHOT_SOURCES_MUST_BE_A_LIST")
        if not isinstance(snapshot.get("counts"), dict):
            raise ValueError("SNAPSHOT_COUNTS_MUST_BE_AN_OBJECT")
        return self.store.put(self.NAMESPACE, snapshot_id, snapshot)

    def get(self, snapshot_id: str) -> dict[str, Any] | None:
        return self.store.get(self.NAMESPACE, snapshot_id)

    def list_snapshot_ids(self) -> list[str]:
        return self.store.list_keys(self.NAMESPACE)
