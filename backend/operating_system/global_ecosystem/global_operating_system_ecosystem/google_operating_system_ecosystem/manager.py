"""Offline-first catalog for Google operating-system families."""
from __future__ import annotations

from typing import Any

GOOGLE_OS_FAMILIES = ("android", "chromeos", "fuchsia")


class GoogleOSEcosystemManager:
    """Describe Google OS families without inspecting or changing the host."""

    NAME = "GOOGLE OS ECOSYSTEM"

    def families(self) -> tuple[str, ...]:
        return GOOGLE_OS_FAMILIES

    def validate_record(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Google OS record must be a dictionary.")
        family = record.get("family")
        if family not in GOOGLE_OS_FAMILIES:
            raise ValueError("Unsupported Google OS family.")
        name = record.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Google OS record requires a non-empty name.")
        return {
            "family": family,
            "name": name.strip(),
            "version": record.get("version"),
            "source_url": record.get("source_url"),
            "metadata_only": True,
            "host_os_detected": False,
        }

    def health(self) -> dict[str, Any]:
        return {
            "name": self.NAME,
            "healthy": True,
            "family_count": len(GOOGLE_OS_FAMILIES),
            "checks": {
                "offline_catalog": True,
                "no_host_os_probe": True,
                "no_install_or_update": True,
            },
            "host_os_detected": False,
        }


def get_manager() -> GoogleOSEcosystemManager:
    return GoogleOSEcosystemManager()
