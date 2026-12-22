"""Per-offering Apple Core family manager; metadata only."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

INVENTORY_PATH = Path(__file__).resolve().parents[1] / "official_offerings_inventory.json"


class AppleOfferingFamilyManager:
    NAME = "APPLE CORE OFFERING FAMILY"
    STATUS = "OFFICIAL_SOURCE_CATALOG"

    def _offering(self) -> dict[str, Any]:
        folder = Path(__file__).resolve().parent.name
        slug = folder.removeprefix("apple_").removesuffix("_core_ecosystem")
        candidates = {slug, f"apple_{slug}"}
        data = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
        for category in data["categories"]:
            for offering in category["items"]:
                if offering["id"] in candidates:
                    return offering
        raise LookupError(f"No Apple offering is registered for {folder}")

    def status(self) -> dict[str, object]:
        offering = self._offering()
        return {
            "success": True,
            "offering_id": offering["id"],
            "name": offering["name"],
            "kind": offering["kind"],
            "category_mapping": offering["core_mapping"],
            "official_source_url": offering["official_source_url"],
            "regional_availability": offering["regional_availability"],
            "lifecycle_status": offering["lifecycle_status"],
            "api_relationship": offering["api_relationship"],
            "status": self.STATUS,
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }

    def get_offering(self) -> dict[str, Any]:
        return self._offering()


def get_manager() -> AppleOfferingFamilyManager:
    return AppleOfferingFamilyManager()


__all__ = ["AppleOfferingFamilyManager", "get_manager"]
