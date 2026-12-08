"""Thread-safe registry for Google Gemini ENGINE instances."""
from threading import RLock
from typing import Any


class GoogleGeminiRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Any] = {}
        self._lock = RLock()

    def register(self, key: str, engine: Any) -> Any:
        normalized = str(key).strip().lower()
        if not normalized:
            raise ValueError("GOOGLE_GEMINI_ENGINE_ID_REQUIRED")
        with self._lock:
            if normalized in self._items:
                raise ValueError("GOOGLE_GEMINI_ENGINE_ALREADY_REGISTERED")
            self._items[normalized] = engine
        return engine

    def get(self, key: str) -> Any | None:
        with self._lock:
            return self._items.get(str(key).strip().lower())

    def list_ids(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(self._items)

    def count(self) -> int:
        with self._lock:
            return len(self._items)
