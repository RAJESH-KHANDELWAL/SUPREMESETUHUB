"""Canonical GitHub Core manager with provider and official-catalog discovery APIs."""
from __future__ import annotations
from typing import Any
from .orchestrator import GitHubCoreOrchestrator
from .domain_runtime import GitHubCoreDomainManager
from .domain_catalog import github_provider_work_map
from .official_product_catalog import (
    list_official_products, get_official_product, list_official_features,
    get_official_feature, official_product_summary,
)
from .service import GitHubCoreEcosystemService

class GitHubCoreManager:
    NAME = "GITHUB CORE ECOSYSTEM"
    ECOSYSTEM_ID = "GITHUB-CORE-ECOSYSTEM"
    def __init__(self) -> None:
        self._orchestrator = GitHubCoreOrchestrator()
        self._service = GitHubCoreEcosystemService()
    def status(self) -> dict[str, Any]: return self._service.status()
    def health(self) -> dict[str, Any]: return self._orchestrator.health()
    def list_products(self, *, enabled_only: bool = False) -> dict[str, Any]:
        return self._orchestrator.list_products(enabled_only=enabled_only)
    def get_product(self, ecosystem_id: str) -> dict[str, Any] | None:
        return self._orchestrator.get_product(ecosystem_id)
    def list_official_products(self) -> list[dict[str, Any]]:
        return list_official_products()
    def get_official_product(self, slug: str) -> dict[str, Any] | None:
        return get_official_product(slug)
    def list_official_features(self, group: str | None = None) -> list[dict[str, Any]]:
        return list_official_features(group)
    def get_official_feature(self, slug: str) -> dict[str, Any] | None:
        return get_official_feature(slug)
    def official_product_summary(self) -> dict[str, Any]:
        return official_product_summary()
    def provider_work_map(self) -> dict[str, Any]: return github_provider_work_map()
    def list_domains(self) -> dict[str, Any]: return self._orchestrator.domains()
    def list_domain_inventory(self) -> list[dict[str, Any]]: return self._orchestrator.domain_inventory()
    def list_families(self, *, enabled_only: bool = False) -> dict[str, Any]:
        return self._orchestrator.list_families(enabled_only=enabled_only)
    def get_family(self, family: str) -> dict[str, Any] | None: return self._orchestrator.get_family(family)
    def list_offerings(self) -> dict[str, Any]: return self._orchestrator.offerings()
    def get_offering(self, family: str) -> dict[str, Any] | None: return self._orchestrator.get_offering(family)
    def dependency_map(self) -> dict[str, Any]: return self._orchestrator.dependency_map()
    def get_domain_manager(self, domain_id: str) -> GitHubCoreDomainManager:
        return GitHubCoreDomainManager(domain_id)

def get_manager() -> GitHubCoreManager: return GitHubCoreManager()
__all__ = ["GitHubCoreManager", "get_manager"]
