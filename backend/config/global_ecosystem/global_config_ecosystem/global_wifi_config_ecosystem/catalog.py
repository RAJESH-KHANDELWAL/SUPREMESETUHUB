"""Global WiFi Config Ecosystem capability catalog.

The catalog is descriptive; entries are not proof of a live integration.
"""

from __future__ import annotations

ECOSYSTEM_ID = "config.global_wifi"
ECOSYSTEM_NAME = "Global WiFi Config Ecosystem"
ECOSYSTEM_PATH = "backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem"

CAPABILITIES = (
    "network_config",
    "device_config",
    "router_config",
    "security_config",
    "authentication_config",
    "policy_config",
    "backup_config",
    "validation",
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
