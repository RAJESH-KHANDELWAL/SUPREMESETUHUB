"""Compatibility facade over the canonical CORE relationship-predicate taxonomy."""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parents[2] / "taxonomy" / "relationship_predicates" / "catalog.json"


def _load_document() -> dict[str, Any]:
    document = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if not isinstance(document.get("records"), list):
        raise ValueError("Canonical relationship-predicate catalog must contain a records array")
    return document


_RELATIONSHIP_DOCUMENT = _load_document()
RELATIONSHIP_TYPES = [
    {
        **deepcopy(record),
        "predicate": record["id"],
        "inverse": record.get("inverse_predicate_id"),
        "directed": record.get("directionality") == "DIRECTED",
    }
    for record in _RELATIONSHIP_DOCUMENT["records"]
]


class RelationshipModelManager:
    """Read-only compatibility view over taxonomy/relationship_predicates/catalog.json."""

    def catalog(self) -> list[dict[str, Any]]:
        return deepcopy(RELATIONSHIP_TYPES)

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "component": "relationship_model",
            "catalog_id": _RELATIONSHIP_DOCUMENT.get("catalog_id"),
            "catalog_version": _RELATIONSHIP_DOCUMENT.get("version"),
            "catalog_status": _RELATIONSHIP_DOCUMENT.get("status"),
            "relationship_predicate_count": len(RELATIONSHIP_TYPES),
            "inverse_integrity": "VALIDATED_BY_CANONICAL_TAXONOMY_TESTS",
            "read_only": True,
            "production_ready": False,
        }


def get_manager() -> RelationshipModelManager:
    return RelationshipModelManager()


__all__ = ["RELATIONSHIP_TYPES", "RelationshipModelManager", "get_manager"]
