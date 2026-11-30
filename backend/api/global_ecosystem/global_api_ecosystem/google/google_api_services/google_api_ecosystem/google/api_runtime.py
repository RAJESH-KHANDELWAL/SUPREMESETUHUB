"""Shared API-layer manager for all Google product offerings."""
from __future__ import annotations

from importlib import import_module
from typing import Any

from backend.global_ecosystem.google_ecosystem.runtime.service import GoogleEcosystemService


API_FAMILY_BY_PRODUCT_ID = {
    "gmail": "gmail",
    "google_chat": "chat",
    "meet": "meet",
    "calendar": "calendar",
    "contacts": "people",
    "drive": "drive",
    "docs": "docs",
    "sheets": "sheets",
    "google_slides": "slides",
    "google_forms": "forms",
    "google_workspace_admin": "admin_sdk",
    "google_groups": "admin_sdk",
    "google_ads": "ads",
    "analytics": "analytics",
    "google_business_profile": "business_profile",
    "cloud": "cloud",
    "firebase": "firebase",
    "maps": "maps",
    "google_gemini": "gemini",
    "vertex_ai": "vertex_ai",
    "google_search_console": "search_console",
    "youtube": "youtube",
    "google_identity": "identity_oauth",
}


class GoogleAPIOfferingManager:
    """Expose real API availability and adapter coverage without inventing endpoints."""

    LAYER = "API"
    API_PACKAGE_ROOT = (
        "backend.api.global_ecosystem.global_api_ecosystem."
        "google_api_ecosystem"
    )

    def __init__(self, offering_id: str) -> None:
        self.offering_id = str(offering_id).strip()
        if not self.offering_id:
            raise ValueError("GOOGLE_OFFERING_ID_REQUIRED")

    def offering(self) -> dict[str, Any]:
        record = GoogleEcosystemService().get_product(self.offering_id)
        if record is None:
            raise KeyError(f"UNKNOWN_GOOGLE_OFFERING: {self.offering_id}")
        return record

    def _adapter(self, family: str | None) -> tuple[bool, str | None]:
        if not family:
            return False, None
        module_name = f"{self.API_PACKAGE_ROOT}.google_{family}_api_ecosystem"
        try:
            module = import_module(module_name)
        except (ImportError, ModuleNotFoundError):
            return False, module_name
        return callable(getattr(module, "APIService", None)), module_name

    def status(self) -> dict[str, Any]:
        record = self.offering()
        api_name = record.get("api")
        availability = str(record.get("availability") or "UNKNOWN")
        integration_mode = str(record.get("integration_mode") or "")
        family = API_FAMILY_BY_PRODUCT_ID.get(self.offering_id)
        adapter_available, adapter_path = self._adapter(family)
        if availability == "DISCONTINUED":
            api_status = "DISCONTINUED"
        elif "REPLACED" in availability:
            api_status = "REPLACED"
        elif not api_name and "REVIEW_REQUIRED" in availability:
            api_status = "API_DISCOVERY_REVIEW_REQUIRED"
        elif not api_name and integration_mode == "SDK_INTEGRATION":
            api_status = "SDK_INTEGRATION_ONLY"
        elif not api_name:
            api_status = "NO_PUBLIC_API_DECLARED"
        else:
            api_status = "API_DECLARED"
        if not api_name and "REVIEW_REQUIRED" in availability:
            adapter_status = "DISCOVERY_REVIEW_REQUIRED"
        elif not api_name:
            adapter_status = "NOT_APPLICABLE_NO_API_DECLARED"
        elif adapter_available:
            adapter_status = "PRODUCT_FAMILY_ADAPTER_AVAILABLE_NOT_LIVE_VERIFIED"
        elif family:
            adapter_status = "REGISTERED_FAMILY_ADAPTER_NOT_IMPORTABLE"
        else:
            adapter_status = "PRODUCT_SPECIFIC_ADAPTER_NOT_IMPLEMENTED"
        return {
            "success": True,
            "provider": "google",
            "layer": self.LAYER,
            "offering_id": self.offering_id,
            "name": record.get("name"),
            "api_name": api_name,
            "api_status": api_status,
            "availability": availability,
            "integration_mode": integration_mode,
            "authentication": record.get("auth"),
            "oauth_scopes": list(record.get("scopes") or []),
            "adapter_family": family,
            "adapter_import_path": adapter_path,
            "adapter_status": adapter_status,
            "endpoint_inventory": [],
            "endpoint_inventory_status": (
                "NOT_ENUMERATED_USE_OFFICIAL_API_DISCOVERY"
                if api_name else "NOT_APPLICABLE"
            ),
            "discovery_directory_url": "https://discovery.googleapis.com/discovery/v1/apis",
            "api_calls_performed": 0,
            "live_connection_verified": False,
            "api_responsibilities": [
                "authentication_and_scope_enforcement",
                "endpoint_and_method_contracts",
                "request_response_serialization",
                "quota_error_and_retry_policy",
                "provider_transport_and_adapter_execution",
            ],
        }


__all__ = ["API_FAMILY_BY_PRODUCT_ID", "GoogleAPIOfferingManager"]
