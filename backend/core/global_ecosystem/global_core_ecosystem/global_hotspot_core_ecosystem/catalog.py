"""Global Hotspot Core Ecosystem capability catalog.

Catalog entries describe intended capabilities; they do not prove live integration.
"""

from __future__ import annotations

ECOSYSTEM_ID = "core.global_hotspot"
ECOSYSTEM_NAME = "Global Hotspot Core Ecosystem"
ECOSYSTEM_PATH = "backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem"

CAPABILITIES = (
    "control",
    "coordination",
    "contracts",
    "registry",
    "lifecycle",
    "governance",
    "service_interfaces",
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
