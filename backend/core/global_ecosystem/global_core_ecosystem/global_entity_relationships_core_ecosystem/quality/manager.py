"""Read-only manager for CORE taxonomy quality findings."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class Manager:
    ECOSYSTEM = "CORE"
    COMPONENT = "taxonomy_quality"
    IMPLEMENTATION_STATUS = "QUALITY_AUDIT_CATALOG_ONLY"

    def load_catalog(self, filename: str = "catalog.json") -> dict[str, Any]:
        path = Path(__file__).resolve().parent / filename
        document = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(document.get("findings"), list):
            raise ValueError("Taxonomy quality catalog must contain a findings array")
        return document

    def status(self) -> dict[str, Any]:
        catalog = self.load_catalog()
        return {
            "success": True,
            "ecosystem": self.ECOSYSTEM,
            "component": self.COMPONENT,
            "implementation_status": self.IMPLEMENTATION_STATUS,
            "catalog_id": catalog.get("catalog_id"),
            "catalog_status": catalog.get("status"),
            "finding_count": len(catalog["findings"]),
            "open_finding_count": sum(item.get("status") == "OPEN_REVIEW" for item in catalog["findings"]),
            "production_ready": False,
            "persistence_enabled": False,
            "write_operations_enabled": False,
        }


def get_manager() -> Manager:
    return Manager()
