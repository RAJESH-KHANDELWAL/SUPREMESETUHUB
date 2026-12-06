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
        with self._lock:
            if normalized in self._items:
                raise ValueError("ENGINE_ALREADY_REGISTERED: " + normalized)
            self._items[normalized] = value
        return value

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
