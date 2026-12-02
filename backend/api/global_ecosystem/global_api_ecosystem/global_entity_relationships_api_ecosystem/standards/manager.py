"""Read-only API adapter to CORE's canonical standards catalog."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

BACKEND_ROOT = Path(__file__).resolve().parents[5]
CORE_STANDARDS_CATALOG = (
    BACKEND_ROOT
    / "core"
    / "global_ecosystem"
    / "global_core_ecosystem"
    / "global_entity_relationships_core_ecosystem"
    / "standards"
    / "catalog.json"
)


class StandardsCatalogAdapter:
    def load_catalog(self) -> dict[str, Any]:
        document = json.loads(CORE_STANDARDS_CATALOG.read_text(encoding="utf-8"))
        if not isinstance(document.get("standards"), list):
            raise ValueError("CORE standards catalog must contain a standards array")
        return document

    def status(self) -> dict[str, Any]:
        catalog = self.load_catalog()
        return {
            "success": True,
            "ecosystem": "API",
            "component": "standards_adapter",
            "source_of_truth": "CORE",
            "catalog_id": catalog.get("catalog_id"),
            "standard_count": len(catalog["standards"]),
            "read_only": True,
            "write_operations_enabled": False,
            "live_integration_verified": False,
        }


def get_manager() -> StandardsCatalogAdapter:
    return StandardsCatalogAdapter()
