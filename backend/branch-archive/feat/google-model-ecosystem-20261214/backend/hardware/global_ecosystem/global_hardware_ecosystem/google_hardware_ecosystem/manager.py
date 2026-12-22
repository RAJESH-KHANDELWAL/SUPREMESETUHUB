"""Offline-first catalog boundary for Google hardware product families."""
from __future__ import annotations

from typing import Any

GOOGLE_HARDWARE_FAMILIES = (
    "pixel_phone",
    "pixel_tablet",
    "pixel_watch",
    "nest",
    "google_tv_chromecast",
    "google_accessory",
)


class GoogleHardwareEcosystemManager:
    """Validate Google hardware catalog metadata without probing devices."""

    NAME = "GOOGLE HARDWARE ECOSYSTEM"

    def families(self) -> tuple[str, ...]:
        return GOOGLE_HARDWARE_FAMILIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Google hardware record must be a dictionary.")
        family = record.get("family")
        if family not in GOOGLE_HARDWARE_FAMILIES:
            raise ValueError("Unsupported Google hardware family.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Google hardware record requires a non-empty name.")
        return {
            "family": family,
            "name": name.strip(),
            "model": record.get("model"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "device_presence_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "family_count": len(GOOGLE_HARDWARE_FAMILIES),
            "checks": {
                "offline_catalog": True,
                "no_device_probe": True,
                "no_account_access": True,
            },
            "device_presence_verified": False,
        }


def get_manager() -> GoogleHardwareEcosystemManager:
    return GoogleHardwareEcosystemManager()
