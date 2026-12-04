"""Canonical manager for the DigitalOcean Core Ecosystem."""
from __future__ import annotations
from typing import Any

from .catalog import get_catalog, list_capabilities
from .product_catalog import get_product, get_product_catalog, list_products
from .orchestrator import DigitalOceanCoreOrchestrator
from .policy import DigitalOceanCorePolicy

class DigitalOceanCoreManager:
    """Read-only provider metadata and official product directory manager."""
    NAME = "DIGITALOCEAN CORE ECOSYSTEM"
    ECOSYSTEM_ID = "DIGITALOCEAN-CORE-ECOSYSTEM"

    def __init__(self) -> None:
        self._orchestrator = DigitalOceanCoreOrchestrator()

    def status(self) -> dict[str, Any]:
        catalog = get_catalog()
        return {
            "success": True, "ecosystem_id": self.ECOSYSTEM_ID, "name": self.NAME,
            "provider": "digitalocean", "status": catalog["status"],
            "capability_count": len(catalog["capabilities"]),
            "product_count": get_product_catalog()["product_count"],
            "live_connection_verified": False, "api_calls_performed": 0,
            "health": self.health(),
        }

    def health(self) -> dict[str, Any]:
        return self._orchestrator.health()

    def list_capabilities(self) -> dict[str, Any]:
        return self._orchestrator.capabilities()

    def get_capability(self, capability: str) -> dict[str, Any] | None:
        if not isinstance(capability, str):
            return None
        return list_capabilities().get(capability.strip().casefold())

    def list_products(self, category: str | None = None) -> list[dict[str, Any]]:
        return list_products(category)

    def get_product(self, product_id: str) -> dict[str, Any] | None:
        return get_product(product_id)

    def product_catalog(self) -> dict[str, Any]:
        return get_product_catalog()

    def validate(self, capability: str, payload: dict[str, Any]) -> dict[str, Any]:
        if self.get_capability(capability) is None:
            raise ValueError("unknown DigitalOcean Core capability")
        DigitalOceanCorePolicy.validate_capability(capability, enabled=True)
        return self._orchestrator.validate(capability, payload)

    def dependency_map(self) -> dict[str, Any]:
        return self._orchestrator.dependency_map()

def get_manager() -> DigitalOceanCoreManager:
    return DigitalOceanCoreManager()

__all__ = ["DigitalOceanCoreManager", "get_manager"]
