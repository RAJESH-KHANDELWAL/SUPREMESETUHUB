"""Thread-safe local registry owned by the GLOBAL AGRICULTURE FOOD NATURAL RESOURCES HUMAN ANIMAL ENGINE."""
from threading import RLock
from typing import Any

class EngineRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Any] = {}
        self._lock = RLock()

    def register(self, key: str, value: Any) -> Any:
        normalized = str(key).strip()
        if not normalized:
            raise ValueError("engine_id is required")
        with self._lock:
            if normalized in self._items:
                raise ValueError(f"engine already registered: {normalized}")
            self._items[normalized] = value
        return value

    def get(self, key: str) -> Any:
        with self._lock:
            return self._items.get(str(key).strip())

    def list_ids(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(self._items)

    def count(self) -> int:
        with self._lock:
            return len(self._items)
