"""Catalog-only manager for Global Hotspot Core Ecosystem."""

from __future__ import annotations

from .catalog import get_catalog


class HotspotCoreEcosystemManager:
    """Expose core catalog metadata without network/device side effects."""

    def catalog(self) -> dict:
        return get_catalog()

    def supports(self, capability: str) -> bool:
        if not isinstance(capability, str) or not capability.strip():
            return False
        return capability.strip() in get_catalog()["capabilities"]
