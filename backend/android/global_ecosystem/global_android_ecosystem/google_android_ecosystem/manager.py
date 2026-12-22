"""Offline-first catalog for Google's Android platform ecosystem."""
from __future__ import annotations

from typing import Any

GOOGLE_ANDROID_LAYERS = ("aosp", "android_platform", "google_mobile_services", "google_play_services")


class GoogleAndroidEcosystemManager:
    """Describe Android and related Google service layers without probing devices."""

    NAME = "GOOGLE ANDROID ECOSYSTEM"

    def layers(self) -> tuple[str, ...]:
        return GOOGLE_ANDROID_LAYERS

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Google Android record must be a dictionary.")
        layer = record.get("layer")
        if layer not in GOOGLE_ANDROID_LAYERS:
            raise ValueError("Unsupported Google Android ecosystem layer.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Google Android record requires a non-empty name.")
        return {
            "layer": layer,
            "name": name.strip(),
            "version": record.get("version"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "device_probed": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "layer_count": len(GOOGLE_ANDROID_LAYERS),
            "checks": {
                "offline_catalog": True,
                "no_device_probe": True,
                "no_install_or_update": True,
                "aosp_and_proprietary_services_distinguished": True,
            },
            "device_probed": False,
        }


def get_manager() -> GoogleAndroidEcosystemManager:
    return GoogleAndroidEcosystemManager()


__all__ = ["GoogleAndroidEcosystemManager", "get_manager"]
