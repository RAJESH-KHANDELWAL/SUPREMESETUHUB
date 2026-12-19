"""Global WiFi Ecosystem capability catalog.

The catalog is descriptive; entries are not proof of a live integration.
"""

from __future__ import annotations

ECOSYSTEM_ID = "wifi.global_wifi"
ECOSYSTEM_NAME = "Global WiFi Ecosystem"
ECOSYSTEM_PATH = "backend/wifi/global_ecosystem/global_wifi_ecosystem"

CAPABILITIES = (
    "discovery",
    "scanning",
    "connection",
    "authentication",
    "security",
    "device_management",
    "router_management",
    "hotspot_management",
    "qr_code_sharing",
    "monitoring",
    "diagnostics",
    "automation",
    "backup",
    "api",
    "adapters",
    "governance",
)

STATUS = "architecture_scaffold"
LIVE_INTEGRATION_VERIFIED = False


def get_catalog() -> dict:
    """Return a defensive, JSON-serializable catalog snapshot."""
    return {
        "ecosystem_id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "path": ECOSYSTEM_PATH,
        "status": STATUS,
        "live_integration_verified": LIVE_INTEGRATION_VERIFIED,
        "capabilities": list(CAPABILITIES),
    }
