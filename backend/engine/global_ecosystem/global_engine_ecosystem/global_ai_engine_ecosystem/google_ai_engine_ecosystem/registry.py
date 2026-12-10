"""Thread-safe registry for Google Gemini ENGINE handlers."""
from threading import RLock
from typing import Any


class GoogleGeminiEngineRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Any] = {}
        self._lock = RLock()

    def register(self, key: str, engine: Any) -> Any:
        normalized = str(key).strip()
        if not normalized:
            raise ValueError("GOOGLE_GEMINI_ENGINE_ID_REQUIRED")
        with self._lock:
            if normalized in self._items:
                raise ValueError("GOOGLE_GEMINI_ENGINE_ALREADY_REGISTERED")
            self._items[normalized] = engine
        return engine

    def get(self, key: str) -> Any:
        with self._lock:
            return self._items.get(str(key).strip())

    def list_ids(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(self._items)

    def count(self) -> int:
        with self._lock:
            return len(self._items)
