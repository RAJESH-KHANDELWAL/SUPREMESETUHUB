"""Offline-first global networking taxonomy and metadata validation."""
from __future__ import annotations

from typing import Any

NETWORK_CATEGORIES = (
    "internet_connectivity", "wifi_wireless", "mobile_network", "ethernet_lan",
    "wan_man", "pan", "router_switch_gateway_modem", "ip_addressing",
    "dns_dhcp", "routing", "network_protocol", "vpn", "firewall_security",
    "cloud_networking", "cdn_load_balancing", "network_monitoring",
    "bandwidth_latency_quality", "data_transport", "bluetooth_nfc",
    "satellite_connectivity", "iot_connectivity",
)


class GlobalNetworkEcosystemManager:
    """Validate descriptive network records without probing or changing networks."""

    NAME = "GLOBAL NETWORK ECOSYSTEM"

    def categories(self) -> tuple[str, ...]:
        return NETWORK_CATEGORIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Network record must be a dictionary.")
        category = record.get("category")
        if category not in NETWORK_CATEGORIES:
            raise ValueError("Unsupported network category.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Network record requires a non-empty name.")
        return {
            "category": category,
            "name": name.strip(),
            "standard": record.get("standard"),
            "provider": record.get("provider"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "connectivity_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "category_count": len(NETWORK_CATEGORIES),
            "checks": {"offline_taxonomy": True, "no_network_scan": True, "no_packet_capture": True, "no_configuration_changes": True},
            "connectivity_verified": False,
        }


def get_manager() -> GlobalNetworkEcosystemManager:
    return GlobalNetworkEcosystemManager()
