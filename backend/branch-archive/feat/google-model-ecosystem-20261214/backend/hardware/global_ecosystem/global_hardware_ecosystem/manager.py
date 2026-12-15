"""Offline-first hardware taxonomy and metadata validation."""
from __future__ import annotations

from typing import Any

HARDWARE_CATEGORIES = (
    "processor",
    "gpu_accelerator",
    "memory",
    "storage_device",
    "motherboard",
    "networking",
    "power_supply",
    "cooling",
    "firmware",
    "peripheral",
    "embedded_system",
    "complete_system",
)


class GlobalHardwareEcosystemManager:
    """Validate descriptive hardware records without probing or controlling devices."""

    NAME = "GLOBAL HARDWARE ECOSYSTEM"

    def categories(self) -> tuple[str, ...]:
        return HARDWARE_CATEGORIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Hardware record must be a dictionary.")
        category = record.get("category")
        if category not in HARDWARE_CATEGORIES:
            raise ValueError("Unsupported hardware category.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Hardware record requires a non-empty name.")
        return {
            "category": category,
            "name": name.strip(),
            "manufacturer": record.get("manufacturer"),
            "model": record.get("model"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "device_presence_verified": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "category_count": len(HARDWARE_CATEGORIES),
            "checks": {
                "offline_taxonomy": True,
                "no_device_probe": True,
                "no_privileged_control": True,
            },
            "device_presence_verified": False,
        }


def get_manager() -> GlobalHardwareEcosystemManager:
    return GlobalHardwareEcosystemManager()
