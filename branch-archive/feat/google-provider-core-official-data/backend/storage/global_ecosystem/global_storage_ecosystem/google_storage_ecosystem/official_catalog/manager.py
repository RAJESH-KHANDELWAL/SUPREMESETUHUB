"""Versioned Google catalog snapshot repository with SHA-256 integrity."""
from __future__ import annotations

from datetime import datetime, timezone
from hashlib import sha256
import json
from typing import Any


class GoogleOfficialCatalogRepository:
    PROVIDER = "GOOGLE"
    NAMESPACE = "google_official_catalog"

    def __init__(self, store: Any) -> None:
        for method in ("put", "get", "list_keys"):
            if not callable(getattr(store, method, None)):
                raise TypeError("STORE_MUST_IMPLEMENT_PUT_GET_LIST_KEYS")
        self.store = store

    @staticmethod
    def _digest(payload: dict[str, Any]) -> str:
        canonical = json.dumps(
            payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")
        ).encode("utf-8")
        return sha256(canonical).hexdigest()

    def save(self, snapshot_id: str, snapshot: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(snapshot, dict) or snapshot.get("provider") != self.PROVIDER:
            raise ValueError("GOOGLE_SNAPSHOT_REQUIRED")
        if snapshot.get("ready_for_storage") is False or snapshot.get("validation_errors"):
            raise ValueError("INVALID_BATCH_CANNOT_BE_STORED")

        sources = snapshot.get("sources")
        counts = snapshot.get("counts")
        if not isinstance(sources, list) or not sources:
            raise ValueError("SNAPSHOT_SOURCES_MUST_BE_A_NON_EMPTY_LIST")
        if not isinstance(counts, dict):
            raise ValueError("SNAPSHOT_COUNTS_MUST_BE_AN_OBJECT")

        payload = dict(snapshot)
        digest = self._digest(payload)
        envelope = {
            "snapshot_id": snapshot_id,
            "provider": self.PROVIDER,
            "schema_version": snapshot.get("schema_version", "1.0.0"),
            "captured_at": datetime.now(timezone.utc).isoformat(),
            "source_references": sources,
            "counts": counts,
            "payload_sha256": digest,
            "payload": payload,
        }
        result = self.store.put(self.NAMESPACE, snapshot_id, envelope)
        response = dict(result) if isinstance(result, dict) else {}
        response.update({"snapshot_id": snapshot_id, "payload_sha256": digest})
        return response

    def get(self, snapshot_id: str) -> dict[str, Any] | None:
        row = self.store.get(self.NAMESPACE, snapshot_id)
        if row is None:
            return None
        payload = row.get("payload")
        if not isinstance(payload, dict) or self._digest(payload) != row.get("payload_sha256"):
            raise ValueError("SNAPSHOT_CHECKSUM_MISMATCH")
        return row

    def list_snapshot_ids(self) -> list[str]:
        return self.store.list_keys(self.NAMESPACE)
