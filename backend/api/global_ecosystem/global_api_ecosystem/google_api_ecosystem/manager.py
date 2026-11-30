"""Application-facing manager for Google's existing API ecosystem registry.

This layer describes the APIs Google exposes and routes callers to the existing
API-family packages. It does not claim that an API is enabled or connected.
"""
from __future__ import annotations

from typing import Any

from .google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    list_google_api_ecosystems,
    list_google_api_groups,
)


class GoogleAPIEcosystemManager:
    """Stable entry point for Google API catalog and service-group metadata."""

    NAME = "GOOGLE API ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = (
        "backend/api/global_ecosystem/global_api_ecosystem/"
        "google_api_ecosystem"
    )

    def hierarchy(self) -> dict[str, Any]:
        """Return Google -> APIs Google exposes -> Google API Ecosystem."""
        return {
            "provider": self.PROVIDER,
            "provider_api_work": (
                "Google APIs, developer interfaces and integration services"
            ),
            "api_ecosystem": self.NAME,
            "api_path": self.ROOT_PATH,
            "service_groups": list_google_api_groups()["groups"],
        }

    def status(self) -> dict[str, Any]:
        """Return catalog status without implying live API connectivity."""
        catalog = GOOGLE_API_ECOSYSTEM
        return {
            "success": True,
            "provider": self.PROVIDER,
            "name": self.NAME,
            "status": catalog["status"],
            "api_count": len(catalog["api_families"]),
            "registered_package_count": len(catalog["children"]),
            "compatibility_alias_count": sum(1 for item in catalog["children"] if item.get("status") == "COMPATIBILITY_ALIAS"),
            "service_group_count": len(catalog["api_service_groups"]),
            "live_connection_verified": False,
            "api_calls_performed": 0,
        }

    def list_groups(self) -> dict[str, Any]:
        return list_google_api_groups()

    def list_apis(self) -> dict[str, Any]:
        return list_google_api_ecosystems()

    def get_api(self, api_id: str) -> dict[str, Any] | None:
        needle = api_id.strip().casefold()
        if not needle:
            return None
        for item in GOOGLE_API_ECOSYSTEM["children"]:
            if (
                str(item.get("id", "")).casefold() == needle
                or str(item.get("folder", "")).casefold() == needle
            ):
                return dict(item)
        return None


def get_manager() -> GoogleAPIEcosystemManager:
    """Return the canonical Google API ecosystem manager."""
    return GoogleAPIEcosystemManager()


__all__ = ["GoogleAPIEcosystemManager", "get_manager"]
