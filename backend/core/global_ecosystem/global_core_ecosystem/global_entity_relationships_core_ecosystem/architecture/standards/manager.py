"""Compatibility facade over the canonical CORE standards catalog."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parents[2] / "standards" / "catalog.json"


def _load_document() -> dict[str, Any]:
    document = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if not isinstance(document.get("standards"), list):
        raise ValueError("Canonical standards catalog must contain a standards array")
    return document


_STANDARDS_DOCUMENT = _load_document()
STANDARDS = [
    {
        **deepcopy(record),
        "standard_id": record["id"],
        "scope": record.get("scope", ""),
        "status_note": record.get("limitations", ""),
    }
    for record in _STANDARDS_DOCUMENT["standards"]
]


class StandardsManager:
    """Read-only compatibility view over standards/catalog.json."""

    def catalog(self) -> list[dict[str, Any]]:
        return deepcopy(STANDARDS)

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "component": "standards",
            "standard_reference_count": len(STANDARDS),
            "catalog_status": _STANDARDS_DOCUMENT.get("status"),
            "read_only": True,
            "production_ready": False,
        }


def get_manager() -> StandardsManager:
    return StandardsManager()


__all__ = ["STANDARDS", "StandardsManager", "get_manager"]
