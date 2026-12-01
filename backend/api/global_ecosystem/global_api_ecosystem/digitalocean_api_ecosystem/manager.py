"""Read-only manager for DigitalOcean's official API inventory."""
from __future__ import annotations
from typing import Any
from .official_api_assessment_catalog import get_api_catalog, list_endpoint_groups

class DigitalOceanAPIManager:
    NAME = "DIGITALOCEAN API ECOSYSTEM"
    def status(self) -> dict[str, Any]:
        catalog = get_api_catalog()
        return {
            "success": True, "provider": "digitalocean", "name": self.NAME,
            "api_surface_count": catalog["api_surface_count"],
            "public_endpoint_group_count": catalog["public_endpoint_group_count"],
            "public_endpoint_count": catalog["public_endpoint_count"],
            "inference_endpoint_group_count": catalog["inference_group_count"],
            "inference_endpoint_count": catalog["inference_endpoint_count"],
            "live_api_calls_enabled": False, "api_calls_performed": 0,
        }
    def catalog(self) -> dict[str, Any]:
        return get_api_catalog()
    def list_endpoint_groups(self) -> list[dict[str, Any]]:
        return list_endpoint_groups()

def get_manager() -> DigitalOceanAPIManager:
    return DigitalOceanAPIManager()

__all__ = ["DigitalOceanAPIManager", "get_manager"]
