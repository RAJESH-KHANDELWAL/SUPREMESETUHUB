"""Thread-safe offline registry for canonical Google ENGINE ecosystem records."""
from __future__ import annotations

from threading import RLock
from typing import Any


class EcosystemRegistry:
    def __init__(self) -> None:
        self._entries: dict[str, Any] = {}
        self._lock = RLock()

    @staticmethod
    def _canonical_id(record: Any) -> str:
        key = getattr(record, "canonical_id", None)
        if not isinstance(key, str) or not key.strip():
            raise ValueError("VALID_CANONICAL_ID_REQUIRED")
        return key.strip()

    def register(self, record: Any) -> Any:
        key = self._canonical_id(record)
        with self._lock:
            if key in self._entries:
                raise ValueError("DUPLICATE_CANONICAL_ID: " + key)
            self._entries[key] = record
        return record

    def get(self, canonical_id: str) -> Any | None:
        if not isinstance(canonical_id, str) or not canonical_id.strip():
            raise ValueError("VALID_CANONICAL_ID_REQUIRED")
        with self._lock:
            return self._entries.get(canonical_id.strip())

    def list_entries(self) -> tuple[Any, ...]:
        with self._lock:
            return tuple(self._entries.values())
