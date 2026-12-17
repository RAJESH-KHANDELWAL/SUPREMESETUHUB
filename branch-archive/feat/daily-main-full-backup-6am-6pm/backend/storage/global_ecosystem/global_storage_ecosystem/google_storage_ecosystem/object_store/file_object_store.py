"""Atomic content-addressed local object storage adapter.

This is application-owned local storage, not a Google-hosted provider connector.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from threading import RLock
from typing import Any

_SAFE_KEY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_SHA256 = re.compile(r"^[a-f0-9]{64}$")


class FileObjectStore:
    """Store immutable SHA-256 blobs with a safe key-to-object index."""

    def __init__(self, root: str | Path) -> None:
        self.root = Path(root).expanduser().resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.objects_root = self.root / "objects"
        self.index_root = self.root / "index"
        self.objects_root.mkdir(parents=True, exist_ok=True)
        self.index_root.mkdir(parents=True, exist_ok=True)
        self._lock = RLock()

    @staticmethod
    def _validate_key(key: str) -> str:
        if not isinstance(key, str) or not _SAFE_KEY.fullmatch(key):
            raise ValueError("INVALID_OBJECT_KEY")
        return key

    def _safe_path(self, path: Path) -> Path:
        resolved = path.resolve()
        if self.root not in resolved.parents:
            raise ValueError("OBJECT_PATH_ESCAPES_ROOT")
        return resolved

    def _blob_path(self, digest: str) -> Path:
        if not isinstance(digest, str) or not _SHA256.fullmatch(digest):
            raise ValueError("INVALID_OBJECT_DIGEST")
        return self._safe_path(self.objects_root / f"{digest}.blob")

    def _index_path(self, key: str) -> Path:
        return self._safe_path(self.index_root / f"{self._validate_key(key)}.json")

    @staticmethod
    def _atomic_write(path: Path, content: bytes) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(
            prefix=".object-write-", suffix=".tmp", dir=str(path.parent)
        )
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)

    def put_bytes(self, key: str, content: bytes) -> dict[str, str | int]:
        key = self._validate_key(key)
        if not isinstance(content, bytes):
            raise TypeError("OBJECT_CONTENT_MUST_BE_BYTES")
        digest = hashlib.sha256(content).hexdigest()
        blob_path = self._blob_path(digest)
        index_path = self._index_path(key)
        metadata = {
            "schema_version": "1.0.0",
            "key": key,
            "sha256": digest,
            "bytes": len(content),
        }
        encoded_metadata = json.dumps(
            metadata, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")

        with self._lock:
            if blob_path.is_file():
                existing = blob_path.read_bytes()
                if hashlib.sha256(existing).hexdigest() != digest:
                    self._atomic_write(blob_path, content)
            else:
                self._atomic_write(blob_path, content)
            self._atomic_write(index_path, encoded_metadata)

        return {
            "key": key,
            "sha256": digest,
            "bytes": len(content),
            "path": str(blob_path),
            "stored": True,
        }

    def _read_metadata(self, key: str) -> dict[str, Any] | None:
        path = self._index_path(key)
        if not path.is_file():
            return None
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError("INVALID_OBJECT_METADATA") from exc
        if (
            not isinstance(value, dict)
            or value.get("key") != key
            or not isinstance(value.get("bytes"), int)
            or value["bytes"] < 0
            or not isinstance(value.get("sha256"), str)
            or not _SHA256.fullmatch(value["sha256"])
        ):
            raise ValueError("INVALID_OBJECT_METADATA")
        return value

    def get_bytes(self, key: str) -> bytes | None:
        key = self._validate_key(key)
        with self._lock:
            metadata = self._read_metadata(key)
            if metadata is None:
                return None
            content = self._blob_path(metadata["sha256"]).read_bytes()
        if len(content) != metadata["bytes"] or hashlib.sha256(content).hexdigest() != metadata["sha256"]:
            raise ValueError("OBJECT_CHECKSUM_MISMATCH")
        return content

    def get_metadata(self, key: str) -> dict[str, Any] | None:
        key = self._validate_key(key)
        with self._lock:
            metadata = self._read_metadata(key)
            return dict(metadata) if metadata is not None else None

    def delete(self, key: str) -> bool:
        key = self._validate_key(key)
        with self._lock:
            metadata = self._read_metadata(key)
            if metadata is None:
                return False
            self._index_path(key).unlink()
            digest = metadata["sha256"]
            still_referenced = False
            for index_file in self.index_root.glob("*.json"):
                try:
                    other = json.loads(index_file.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    still_referenced = True
                    break
                if isinstance(other, dict) and other.get("sha256") == digest:
                    still_referenced = True
                    break
            if not still_referenced:
                blob = self._blob_path(digest)
                if blob.is_file():
                    blob.unlink()
            return True

    def list_keys(self) -> list[str]:
        with self._lock:
            keys = []
            for path in self.index_root.glob("*.json"):
                key = path.stem
                if _SAFE_KEY.fullmatch(key):
                    keys.append(key)
            return sorted(keys)
