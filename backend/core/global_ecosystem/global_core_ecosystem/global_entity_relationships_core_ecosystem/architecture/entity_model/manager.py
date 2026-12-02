"""Compatibility facade over the canonical CORE entity-class taxonomy."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parents[2] / "taxonomy" / "entity_classes" / "catalog.json"


def _load_document() -> dict[str, Any]:
    document = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if not isinstance(document.get("records"), list):
        raise ValueError("Canonical entity-class catalog must contain a records array")
    return document


_ENTITY_DOCUMENT = _load_document()
ENTITY_TYPES = [
    {
        **deepcopy(record),
        "entity_type": record["id"],
        "definition": record.get("proposed_definition", ""),
    }
    for record in _ENTITY_DOCUMENT["records"]
]


class EntityModelManager:
    """Read-only compatibility view over taxonomy/entity_classes/catalog.json."""

    def catalog(self) -> list[dict[str, Any]]:
        return deepcopy(ENTITY_TYPES)

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "component": "entity_model",
            "catalog_id": _ENTITY_DOCUMENT.get("catalog_id"),
            "catalog_version": _ENTITY_DOCUMENT.get("version"),
            "catalog_status": _ENTITY_DOCUMENT.get("status"),
            "entity_type_count": len(ENTITY_TYPES),
            "read_only": True,
            "production_ready": False,
        }


def get_manager() -> EntityModelManager:
    return EntityModelManager()


__all__ = ["ENTITY_TYPES", "EntityModelManager", "get_manager"]
