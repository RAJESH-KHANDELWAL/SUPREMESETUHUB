"""Thread-safe in-memory registry for Google ENGINE runtime handlers and objects."""
from __future__ import annotations

from threading import RLock
from typing import Any


class EngineRegistry:
    """Register and retrieve uniquely named engine objects within one process."""

    def __init__(self) -> None:
        self._items: dict[str, Any] = {}
        self._lock = RLock()

    @staticmethod
    def _normalize_key(key: str) -> str:
        if not isinstance(key, str):
            raise TypeError("ENGINE_ID_MUST_BE_STRING")
        normalized = key.strip()
        if not normalized:
            raise ValueError("ENGINE_ID_REQUIRED")
        return normalized

    def register(self, key: str, value: Any) -> Any:
        normalized = self._normalize_key(key)
        self.register_many({normalized: value})
        return value

    def register_many(self, items: dict[str, Any]) -> dict[str, Any]:
        """Atomically register a batch, rejecting conflicts before any mutation."""
        if not isinstance(items, dict):
            raise TypeError("ENGINE_REGISTRATION_BATCH_MUST_BE_A_DICTIONARY")
        normalized: dict[str, Any] = {}
        for key, value in items.items():
            name = self._normalize_key(key)
            if name in normalized:
                raise ValueError("ENGINE_DUPLICATE_ID_IN_REGISTRATION_BATCH: " + name)
            normalized[name] = value
        with self._lock:
            conflicts = [name for name in normalized if name in self._items]
            if conflicts:
                raise ValueError("ENGINE_ALREADY_REGISTERED: " + conflicts[0])
            self._items.update(normalized)
        return dict(normalized)

    def get(self, key: str) -> Any | None:
        normalized = self._normalize_key(key)
        with self._lock:
            return self._items.get(normalized)

    def list_ids(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(self._items)

    def count(self) -> int:
        with self._lock:
            return len(self._items)
