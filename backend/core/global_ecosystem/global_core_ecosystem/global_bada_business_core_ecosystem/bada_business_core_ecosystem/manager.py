"""Product-level Bada Business CORE manager; catalog metadata only."""
from __future__ import annotations

from typing import Any

from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.manager import (
    get_link_catalog,
    validate_link_catalog,
)

PRODUCT = {
    "provider": "bada_business",
    "product_id": "bada_business",
    "product_name": "Bada Business",
    "category": "BUSINESS_EDUCATION_AND_COACHING",
    "core_folder": "bada_business_core_ecosystem",
    "api_folder": "bada_business_api_ecosystem",
    "registration_status": "CATALOG_REGISTERED",
    "live_connection_verified": False,
}


class BadaBusinessProductCoreManager:
    """Expose product metadata and the shared CORE link catalogue."""

    def get_product(self) -> dict[str, Any]:
        return dict(PRODUCT)

    def status(self) -> dict[str, Any]:
        catalog = get_link_catalog()
        return {
            "success": True,
            **self.get_product(),
            "link_count": catalog.get("link_count", 0),
            "catalog_status": catalog.get("status"),
        }

    def capabilities(self) -> dict[str, Any]:
        validation = validate_link_catalog()
        return {
            "success": True,
            "product_id": PRODUCT["product_id"],
            "declared": ["read_link_catalog", "validate_link_catalog"],
            "catalog_validation": validation,
            "note": "Catalogue capabilities only; no authenticated provider operations are implemented.",
        }


def get_manager() -> BadaBusinessProductCoreManager:
    return BadaBusinessProductCoreManager()


__all__ = ["BadaBusinessProductCoreManager", "get_manager", "PRODUCT"]
