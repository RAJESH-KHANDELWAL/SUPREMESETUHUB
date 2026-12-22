"""Minimal manager for Global WiFi Engine Ecosystem; no device/network side effects."""

from __future__ import annotations

from .catalog import get_catalog


class WiFiEcosystemManager:
    """Expose catalog metadata and validate requested capability names."""

    def catalog(self) -> dict:
        return get_catalog()

    def supports(self, capability: str) -> bool:
        if not isinstance(capability, str) or not capability.strip():
            return False
        return capability.strip() in get_catalog()["capabilities"]
