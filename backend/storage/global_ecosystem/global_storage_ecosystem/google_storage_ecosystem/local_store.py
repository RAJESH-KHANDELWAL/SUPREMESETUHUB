"""Durable local JSON storage adapter for Google ecosystem runtime records.

This is an application-owned storage backend, not Google Drive or Google Cloud
Storage. Provider-backed storage adapters can implement the same interface.
"""
from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from threading import RLock
from typing import Any


_SAFE_KEY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


class LocalJSONStore:
    """Atomic JSON record store constrained to a configured root directory."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    @staticmethod
    def _validate_segment(value: str, label: str) -> str:
        if not isinstance(value, str) or not _SAFE_KEY.fullmatch(value):
            raise ValueError(f"INVALID_STORAGE_{label.upper()}")
        return value

    def _record_path(self, namespace: str, key: str) -> Path:
        namespace = self._validate_segment(namespace, "namespace")
        key = self._validate_segment(key, "key")
        path = (self.root / namespace / f"{key}.json").resolve()
        if self.root not in path.parents:
            raise ValueError("STORAGE_PATH_ESCAPES_ROOT")
        return path

    def put(self, namespace: str, key: str, value: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(value, dict):
            raise TypeError("STORAGE_VALUE_MUST_BE_A_JSON_OBJECT")
        path = self._record_path(namespace, key)
        encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        with self._lock:
            path.parent.mkdir(parents=True, exist_ok=True)
            fd, temporary = tempfile.mkstemp(prefix=".write-", suffix=".tmp", dir=str(path.parent))
            try:
                with os.fdopen(fd, "wb") as handle:
                    handle.write(encoded)
                    handle.flush()
                    os.fsync(handle.fileno())
                os.replace(temporary, path)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
        return {"namespace": namespace, "key": key, "bytes": len(encoded), "stored": True}

    def get(self, namespace: str, key: str) -> dict[str, Any] | None:
        path = self._record_path(namespace, key)
        with self._lock:
            if not path.is_file():
                return None
            with path.open("r", encoding="utf-8") as handle:
                value = json.load(handle)
        if not isinstance(value, dict):
            raise ValueError("STORED_RECORD_MUST_BE_A_JSON_OBJECT")
        return value

    def delete(self, namespace: str, key: str) -> bool:
        path = self._record_path(namespace, key)
        with self._lock:
            if not path.is_file():
                return False
            path.unlink()
            return True

    def list_keys(self, namespace: str) -> list[str]:
        namespace = self._validate_segment(namespace, "namespace")
        directory = (self.root / namespace).resolve()
        if self.root not in directory.parents:
            raise ValueError("STORAGE_PATH_ESCAPES_ROOT")
        if not directory.is_dir():
            return []
        return sorted(path.stem for path in directory.glob("*.json") if path.is_file())
