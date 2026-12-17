"""Offline Google networking service catalog; no cloud API calls are made."""
from __future__ import annotations

from typing import Any

GOOGLE_NETWORK_SERVICES = (
    "cloud_vpc", "cloud_dns", "cloud_load_balancing", "cloud_cdn",
    "cloud_vpn", "cloud_interconnect", "network_connectivity_center",
    "cloud_nat", "network_intelligence_center",
)


class GoogleNetworkEcosystemManager:
    NAME = "GOOGLE NETWORK ECOSYSTEM"

    def services(self) -> tuple[str, ...]:
        return GOOGLE_NETWORK_SERVICES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Google network record must be a dictionary.")
        service = record.get("service")
        if service not in GOOGLE_NETWORK_SERVICES:
            raise ValueError("Unsupported Google networking service.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Google network record requires a non-empty name.")
        return {
            "service": service,
            "name": name.strip(),
            "region": record.get("region"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "live_google_connection_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "service_count": len(GOOGLE_NETWORK_SERVICES),
            "checks": {"offline_catalog": True, "no_credentials_loaded": True, "no_google_api_calls": True},
            "live_google_connection_verified": False,
        }


def get_manager() -> GoogleNetworkEcosystemManager:
    return GoogleNetworkEcosystemManager()
