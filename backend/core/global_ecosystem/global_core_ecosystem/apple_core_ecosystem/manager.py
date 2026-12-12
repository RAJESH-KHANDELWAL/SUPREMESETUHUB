"""Canonical entry point for Apple Core metadata and official offering discovery."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .orchestrator import AppleCoreOrchestrator
from .domain_runtime import AppleCoreDomainManager
from .service import AppleCoreEcosystemService

INVENTORY_PATH = Path(__file__).with_name("official_offerings_inventory.json")
CORE_PACKAGE_PATH = "backend/core/global_ecosystem/global_core_ecosystem/apple_core_ecosystem"
API_INVENTORY_PATH = "backend/api/global_ecosystem/global_api_ecosystem/apple_api_ecosystem/official_api_inventory.json"


class AppleCoreManager:
    NAME = "APPLE CORE ECOSYSTEM"
    ECOSYSTEM_ID = "APPLE-CORE-ECOSYSTEM"

    def __init__(self) -> None:
        self._orchestrator = AppleCoreOrchestrator()
        self._service = AppleCoreEcosystemService()

    def status(self) -> dict[str, Any]:
        return self._service.status()

    def health(self) -> dict[str, Any]:
        return self._orchestrator.health()

    def list_products(self, *, enabled_only: bool = False) -> dict[str, Any]:
        return self._orchestrator.list_products(enabled_only=enabled_only)

    def get_product(self, ecosystem_id: str) -> dict[str, Any] | None:
        return self._orchestrator.get_product(ecosystem_id)

    def list_domains(self) -> dict[str, Any]:
        return self._orchestrator.domains()

    def list_domain_inventory(self) -> list[dict[str, Any]]:
        return self._orchestrator.domain_inventory()

    def list_offerings(self) -> dict[str, Any]:
        """Return the eight integration-focused Core registrations."""
        return self._orchestrator.offerings()

    def get_offering(self, product_id: str) -> dict[str, Any] | None:
        return self._orchestrator.get_offering(product_id)

    def _official_inventory(self) -> dict[str, Any]:
        return json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))

    def list_official_categories(self) -> list[dict[str, Any]]:
        return self._official_inventory()["categories"]

    def list_official_offerings(self, category_id: str | None = None) -> list[dict[str, Any]]:
        """Return all 187 canonical Apple offering-family records with direct Core paths."""
        categories = self.list_official_categories()
        if category_id is not None:
            normalized = category_id.strip().lower()
            categories = [category for category in categories if category["id"] == normalized]
        results: list[dict[str, Any]] = []
        for category in categories:
            for item in category["items"]:
                slug = item["id"].removeprefix("apple_")
                folder = f"apple_{slug}_core_ecosystem"
                results.append({
                    **item,
                    "category_id": category["id"],
                    "category_name": category["name"],
                    "folder": folder,
                    "core_module": f"{CORE_PACKAGE_PATH}/{folder}",
                    "layer": "CORE",
                })
        return results

    def get_official_offering(self, offering_id: str) -> dict[str, Any] | None:
        normalized = offering_id.strip().lower()
        if not normalized:
            return None
        return next(
            (item for item in self.list_official_offerings() if item["id"] == normalized),
            None,
        )

    def provider_work_map(self) -> dict[str, Any]:
        """Expose Apple -> official offerings -> direct Core family packages."""
        inventory = self._official_inventory()
        categories = []
        for category in inventory["categories"]:
            offerings = []
            for item in category["items"]:
                slug = item["id"].removeprefix("apple_")
                folder = f"apple_{slug}_core_ecosystem"
                offerings.append({
                    **item,
                    "folder": folder,
                    "core_module": f"{CORE_PACKAGE_PATH}/{folder}",
                    "layer": "CORE",
                })
            categories.append({
                "category_id": category["id"],
                "name": category["name"],
                "offering_count": len(offerings),
                "offerings": offerings,
            })
        return {
            "success": True,
            "provider": "apple",
            "provider_name": "Apple",
            "core_ecosystem": self.ECOSYSTEM_ID,
            "official_inventory_path": str(INVENTORY_PATH),
            "api_inventory_path": API_INVENTORY_PATH,
            "category_count": len(categories),
            "offering_count": sum(item["offering_count"] for item in categories),
            "categories": categories,
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }

    def dependency_map(self) -> dict[str, Any]:
        return self._orchestrator.dependency_map()

    def get_domain_manager(self, domain_id: str) -> AppleCoreDomainManager:
        return AppleCoreDomainManager(domain_id)


def get_manager() -> AppleCoreManager:
    return AppleCoreManager()


__all__ = ["AppleCoreManager", "get_manager"]
