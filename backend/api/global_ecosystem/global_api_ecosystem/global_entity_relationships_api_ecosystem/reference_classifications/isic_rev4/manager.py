"""API adapter metadata for the CORE-owned ISIC Rev.4 classification."""
from __future__ import annotations

from importlib import import_module

CLASSIFICATION_ID = "UNSD-ISIC-REV4"
CORE_PACKAGE = "backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.reference_classifications.isic_rev4"


def status() -> dict[str, object]:
    return {
        "success": True,
        "owner": "API_ADAPTER",
        "canonical_owner": "CORE",
        "classification_id": CLASSIFICATION_ID,
        "implementation_status": "READ_ONLY_ADAPTER_CONTRACT",
        "core_package": CORE_PACKAGE,
        "http_endpoint_enabled": False,
        "authentication_enabled": False,
        "persistence_enabled": False,
    }


def list_sections() -> list[dict[str, str]]:
    """Delegate to CORE; fail clearly if the canonical package is unavailable."""
    core = import_module(f"{CORE_PACKAGE}.manager")
    return core.list_sections()


def get_section(code: str) -> dict[str, str] | None:
    core = import_module(f"{CORE_PACKAGE}.manager")
    return core.get_section(code)
