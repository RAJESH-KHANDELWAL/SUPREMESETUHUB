"""Read-only index of Google official catalog snapshots already stored in this repository.

Counts are source-scoped. They must not be summed into a single Google-wide total:
Google catalogs overlap, and API Discovery counts API/version entries rather than products.
"""
from __future__ import annotations

from typing import Any

GOOGLE_OFFICIAL_SOURCES = {
    "consumer_products": {
        "title": "Google products and services",
        "url": "https://about.google/products/",
        "catalog_module": "backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.official_directory_catalog",
        "count_semantics": "unique displayed product names in the checked-in directory snapshot",
        "status": "SNAPSHOT_REQUIRES_REFRESH",
    },
    "google_cloud_quick_reference": {
        "title": "Google Cloud products at a glance",
        "url": "https://docs.cloud.google.com/docs/product-list",
        "catalog_module": "backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_cloud_official_catalog",
        "count_semantics": "entries in the checked-in quick-reference snapshot; not the complete commercial catalog",
        "status": "SNAPSHOT_REQUIRES_REFRESH",
    },
    "google_cloud_products": {
        "title": "Google Cloud products and services",
        "url": "https://cloud.google.com/products",
        "count_semantics": "Google currently advertises 150+ products; marketing headline, not an exact itemized count",
        "status": "OFFICIAL_LIVE_DIRECTORY",
    },
    "developer_products": {
        "title": "Google for Developers products",
        "url": "https://developers.google.com/products",
        "count_semantics": "official developer product directory; category pages may overlap other catalogs",
        "status": "OFFICIAL_LIVE_DIRECTORY",
    },
    "workspace_developer_products": {
        "title": "Google Workspace developer products",
        "url": "https://developers.google.com/workspace/products",
        "count_semantics": "Workspace developer platforms, extensions, apps and APIs; not all are separate end-user products",
        "status": "OFFICIAL_LIVE_DIRECTORY",
    },
    "google_api_discovery": {
        "title": "Google API Discovery Service",
        "url": "https://discovery.googleapis.com/discovery/v1/apis",
        "documentation_url": "https://developers.google.com/discovery",
        "count_semantics": "API/version directory entries; one API can have multiple versions",
        "status": "DYNAMIC_OFFICIAL_ENDPOINT_NOT_SNAPSHOTTED",
    },
}

def _load_catalog(module_path: str) -> dict[str, Any]:
    import importlib
    module = importlib.import_module(module_path)
    return module.get_catalog()

def get_official_inventory() -> dict[str, Any]:
    """Return official source metadata and available checked-in snapshot counts."""
    result: dict[str, Any] = {
        "provider": "Google",
        "scope": "official public product, service, developer and API directories",
        "single_official_global_total": None,
        "total_note": (
            "Google does not publish one consolidated total across these overlapping "
            "catalogs. Keep counts source-scoped and deduplicate only after entity matching."
        ),
        "sources": [],
    }
    for source_id, metadata in GOOGLE_OFFICIAL_SOURCES.items():
        item = {"source_id": source_id, **metadata}
        module_path = metadata.get("catalog_module")
        if module_path:
            try:
                snapshot = _load_catalog(module_path)
                item["snapshot_count"] = snapshot.get("count")
                item["snapshot_source_updated"] = snapshot.get("source_updated")
                item["snapshot_status"] = "AVAILABLE_BUT_REQUIRES_REFRESH"
            except (ImportError, AttributeError, ModuleNotFoundError) as exc:
                item["snapshot_status"] = "UNAVAILABLE"
                item["snapshot_error"] = type(exc).__name__
        result["sources"].append(item)
    return result

__all__ = ["GOOGLE_OFFICIAL_SOURCES", "get_official_inventory"]
