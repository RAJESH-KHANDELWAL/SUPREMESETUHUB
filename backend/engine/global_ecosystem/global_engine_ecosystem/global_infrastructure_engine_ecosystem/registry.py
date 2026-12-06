"""Thread-safe in-memory registry for infrastructure ENGINE descriptors."""
from threading import RLock
from typing import Any

class InfrastructureEngineRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Any] = {}
        self._lock = RLock()

    def register(self, key: str, descriptor: Any) -> Any:
        normalized = str(key).strip()
        if not normalized:
            raise ValueError("execution_id is required")
        with self._lock:
            if normalized in self._items:
                raise ValueError(f"execution_id already registered: {normalized}")
            self._items[normalized] = descriptor
        return descriptor

    def get(self, key: str) -> Any:
        with self._lock:
            return self._items.get(str(key).strip())

    def count(self) -> int:
        with self._lock:
            return len(self._items)
