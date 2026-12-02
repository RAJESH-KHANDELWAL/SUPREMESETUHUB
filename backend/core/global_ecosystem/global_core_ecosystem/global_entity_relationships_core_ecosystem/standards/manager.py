"""Read-only manager for the CORE technical standards reference catalog."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).resolve().parent / "catalog.json"


class Manager:
    ECOSYSTEM = "CORE"
    COMPONENT = "standards"
    IMPLEMENTATION_STATUS = "REFERENCE_CATALOG_ONLY"

    def load_catalog(self, filename: str = "catalog.json") -> dict[str, Any]:
        path = Path(__file__).resolve().parent / filename
        document = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(document.get("standards"), list):
            raise ValueError("Standards catalog must contain a standards array")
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
            "standard_count": len(catalog["standards"]),
            "production_ready": False,
            "persistence_enabled": False,
            "write_operations_enabled": False,
            "live_provider_integrations_verified": False,
        }


def get_manager() -> Manager:
    return Manager()
