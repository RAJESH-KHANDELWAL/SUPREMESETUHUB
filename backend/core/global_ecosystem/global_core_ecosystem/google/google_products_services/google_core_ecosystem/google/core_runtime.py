"""Shared manager runtime for every registered Google product Core offering."""
from __future__ import annotations

from typing import Any

from backend.global_ecosystem.google_ecosystem.runtime.service import GoogleEcosystemService


_DETAIL_FIELDS = {
    "what": "what",
    "when": "when_to_use",
    "where": "where_available",
    "how": "how_accessed",
    "why": "why_it_exists",
}


class GoogleCoreOfferingManager:
    """Read the canonical Google product registry for one offering."""

    LAYER = "CORE"

    def __init__(self, offering_id: str) -> None:
        self.offering_id = str(offering_id).strip()
        if not self.offering_id:
            raise ValueError("GOOGLE_OFFERING_ID_REQUIRED")

    def offering(self) -> dict[str, Any]:
        record = GoogleEcosystemService().get_product(self.offering_id)
        if record is None:
            raise KeyError(f"UNKNOWN_GOOGLE_OFFERING: {self.offering_id}")
        return record

    def status(self) -> dict[str, Any]:
        record = self.offering()
        details = {
            key: record.get(field) if field != "what" else record.get("name")
            for key, field in _DETAIL_FIELDS.items()
        }
        missing = [key for key, value in details.items() if not value]
        return {
            "success": True,
            "provider": "google",
            "layer": self.LAYER,
            "offering_id": self.offering_id,
            "name": record.get("name"),
            "category": record.get("category"),
            "details": details,
            "detail_status": (
                "DETAILS_PENDING" if missing
                else "SOURCE_CATALOG_SUMMARY_NOT_PRODUCT_VERIFIED"
                if record.get("detail_granularity") == "SOURCE_CATALOG_SUMMARY"
                else "PRODUCT_SPECIFIC_DETAILS_VERIFIED"
            ),
            "missing_detail_fields": missing,
            "api_reference": record.get("api"),
            "api_availability": record.get("availability"),
            "core_responsibilities": [
                "offering_identity",
                "capability_and_category_metadata",
                "lifecycle_and_readiness",
                "policy_and_entitlement_boundaries",
            ],
            "api_transport_owned_by": "GOOGLE_API_ECOSYSTEM",
            "live_connection_verified": False,
        }

    def capabilities(self) -> dict[str, Any]:
        record = self.offering()
        return {
            "offering_id": self.offering_id,
            "category": record.get("category"),
            "declared_api": record.get("api"),
            "integration_mode": record.get("integration_mode"),
            "availability": record.get("availability"),
            "scopes": list(record.get("scopes") or []),
        }


__all__ = ["GoogleCoreOfferingManager"]
