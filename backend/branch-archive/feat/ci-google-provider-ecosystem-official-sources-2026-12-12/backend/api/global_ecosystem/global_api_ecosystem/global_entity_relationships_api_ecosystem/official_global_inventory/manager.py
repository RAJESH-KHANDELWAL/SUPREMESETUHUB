"""Read-only API adapter for the CORE-owned official source inventory."""
from __future__ import annotations
from importlib import import_module

CORE_PACKAGE = "backend.core.global_ecosystem.global_core_ecosystem.global_entity_relationships_core_ecosystem.official_global_inventory"

def _core():
    return import_module(f"{CORE_PACKAGE}.manager")

def list_sources(domain: str | None = None) -> list[dict[str, str]]:
    return _core().list_sources(domain)

def get_source(source_id: str) -> dict[str, str] | None:
    return _core().get_source(source_id)

def status() -> dict[str, object]:
    return {
        "success": True,
        "owner": "API_ADAPTER",
        "canonical_owner": "CORE",
        "inventory_status": "READ_ONLY_ADAPTER_CONTRACT",
        "http_endpoint_enabled": False,
        "authentication_enabled": False,
    }
