"""Global WiFi Engine Ecosystem capability catalog.

The catalog is descriptive; entries are not proof of a live integration.
"""

from __future__ import annotations

ECOSYSTEM_ID = "engine.global_wifi"
ECOSYSTEM_NAME = "Global WiFi Engine Ecosystem"
ECOSYSTEM_PATH = "backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem"

CAPABILITIES = (
    "discovery",
    "scanning",
    "connection",
    "disconnection",
    "network_selection",
    "operation_dispatch",
    "monitoring",
    "diagnostics",
    "automation",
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
