"""Shared, deterministic helpers for the Global Python Ecosystem."""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping, Sequence
from typing import Any


class GlobalAlgorithmKernel:
    """Language-native counterpart of the global ecosystem utility kernel."""

    SECRET_KEYS = {
        "password", "passwd", "secret", "token", "access_token",
        "refresh_token", "api_key", "apikey", "authorization",
        "client_secret", "private_key",
    }

    @staticmethod
    def normalize_identifier(value: str) -> str:
        normalized = re.sub(r"[^a-z0-9]+", "-", value.strip().lower())
        return normalized.strip("-")

    @classmethod
    def canonical_json(cls, value: Any) -> str:
        def normalize(item: Any) -> Any:
            if isinstance(item, Mapping):
                return {
                    str(key): normalize(item[key])
                    for key in sorted(item, key=lambda key: str(key))
                }
            if isinstance(item, (list, tuple)):
                return [normalize(child) for child in item]
            if item is None or isinstance(item, (str, int, float, bool)):
                return item
            raise TypeError(f"Unsupported canonical JSON value: {type(item).__name__}")

        return json.dumps(
            normalize(value),
            ensure_ascii=False,
            separators=(",", ":"),
            allow_nan=False,
        )

    @classmethod
    def stable_hash(cls, value: Any, algorithm: str = "sha256") -> str:
        try:
            digest = hashlib.new(algorithm)
        except ValueError as exc:
            raise ValueError("Unsupported hash algorithm.") from exc
        digest.update(cls.canonical_json(value).encode("utf-8"))
        return digest.hexdigest()

    @staticmethod
    def paginate(
        items: Sequence[Any],
        page: int = 1,
        per_page: int = 25,
        max_per_page: int = 100,
    ) -> dict[str, Any]:
        if page < 1 or per_page < 1 or max_per_page < 1:
            raise ValueError("Page and page-size values must be positive.")
        size = min(per_page, max_per_page)
        total = len(items)
        start = (page - 1) * size
        return {
            "items": list(items[start : start + size]),
            "page": page,
            "per_page": size,
            "total": total,
            "total_pages": (total + size - 1) // size if total else 0,
        }

    @staticmethod
    def retry_delay_seconds(
        attempt: int,
        base_seconds: int = 1,
        max_seconds: int = 60,
    ) -> int:
        if attempt < 1 or base_seconds < 0 or max_seconds < 0:
            raise ValueError("Invalid retry delay parameters.")
        return min(max_seconds, base_seconds * (2 ** min(attempt - 1, 30)))

    @classmethod
    def redact(cls, value: Any) -> Any:
        if not isinstance(value, Mapping):
            return value
        cleaned: dict[Any, Any] = {}
        for key, item in value.items():
            normalized = re.sub(r"[^a-z0-9]+", "_", key.lower()) if isinstance(key, str) else ""
            secret = (
                normalized in cls.SECRET_KEYS
                or normalized.endswith("_token")
                or normalized.endswith("_secret")
                or normalized.endswith("_api_key")
            )
            cleaned[key] = "[REDACTED]" if secret else cls.redact(item)
        return cleaned
