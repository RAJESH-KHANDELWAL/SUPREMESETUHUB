"""Compatibility import path for the canonical nested Google Core Ecosystem."""
from pathlib import Path

__path__ = [str(
    Path(__file__).resolve().parent.parent
    / "google"
    / "google_products_services"
    / "google_core_ecosystem"
)]

from .catalog import GOOGLE_CORE_ECOSYSTEM, get_google_core_catalog, list_google_core_modules
from .contracts import CoreResult, Readiness, SecretReference, TenantContext
from .domain_catalog import (
    DOMAIN_DEFINITIONS,
    google_domain_summary,
    google_provider_work_map,
    list_google_domain_inventory,
)
from .domain_runtime import GoogleCoreDomainManager
from .manager import GoogleCoreManager, get_manager
from .module_service import GoogleProductCoreService
from .orchestrator import GoogleCoreOrchestrator
from .policy import GoogleCorePolicy, GoogleCorePolicyError
from .product_catalog import google_offerings_summary, list_google_offerings
from .service import GoogleCoreEcosystemService

__all__ = [
    "GOOGLE_CORE_ECOSYSTEM", "get_google_core_catalog", "list_google_core_modules",
    "CoreResult", "Readiness", "SecretReference", "TenantContext",
    "DOMAIN_DEFINITIONS", "google_domain_summary", "google_provider_work_map",
    "list_google_domain_inventory", "GoogleCoreManager", "get_manager",
    "GoogleProductCoreService", "GoogleCoreDomainManager", "GoogleCoreOrchestrator",
    "GoogleCorePolicy", "GoogleCorePolicyError", "google_offerings_summary",
    "list_google_offerings", "GoogleCoreEcosystemService",
]
