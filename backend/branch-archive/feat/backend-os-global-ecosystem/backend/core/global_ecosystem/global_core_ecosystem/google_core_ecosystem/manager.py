"""Central manager for the Google Core Ecosystem.

Coordinates catalog, domain and product metadata only. It does not perform
OAuth, Google API requests, persistence or background execution.
"""
from __future__ import annotations
from typing import Any
from .orchestrator import GoogleCoreOrchestrator
from .domain_runtime import GoogleCoreDomainManager
from .domain_catalog import google_provider_work_map
from .service import GoogleCoreEcosystemService

class GoogleCoreManager:
    NAME = "GOOGLE CORE ECOSYSTEM"
    ECOSYSTEM_ID = "GOOGLE-CORE-ECOSYSTEM"
    def __init__(self) -> None:
        self._orchestrator = GoogleCoreOrchestrator()
        self._service = GoogleCoreEcosystemService()
    def status(self) -> dict[str, Any]:
        return self._service.status()
    def health(self) -> dict[str, Any]:
        return self._orchestrator.health()
    def list_products(self, *, enabled_only: bool = False) -> dict[str, Any]:
        return self._orchestrator.list_products(enabled_only=enabled_only)
    def get_product(self, ecosystem_id: str) -> dict[str, Any] | None:
        return self._orchestrator.get_product(ecosystem_id)
    def provider_work_map(self) -> dict[str, Any]:
        return google_provider_work_map()
    def list_domains(self) -> dict[str, Any]:
        return self._orchestrator.domains()
    def list_domain_inventory(self) -> list[dict[str, Any]]:
        return self._orchestrator.domain_inventory()
    def list_offerings(self) -> dict[str, Any]:
        return self._orchestrator.offerings()
    def get_offering(self, product_id: str) -> dict[str, Any] | None:
        return self._orchestrator.get_offering(product_id)
    def official_catalog(self) -> dict[str, Any]:
        from .official_catalog.manager import GoogleOfficialCatalogManager
        return GoogleOfficialCatalogManager().status()
    def dependency_map(self) -> dict[str, Any]:
        return self._orchestrator.dependency_map()
    def get_domain_manager(self, domain_id: str) -> GoogleCoreDomainManager:
        return GoogleCoreDomainManager(domain_id)

def get_manager() -> GoogleCoreManager:
    return GoogleCoreManager()

__all__ = ["GoogleCoreManager", "get_manager"]
