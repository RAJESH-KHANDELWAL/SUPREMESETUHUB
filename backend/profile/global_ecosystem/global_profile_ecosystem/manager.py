"""Metadata and validation manager for Global Profile Ecosystem."""
from __future__ import annotations
from typing import Any
from .catalog import PROFILE_TYPES, get_catalog


class GlobalProfileEcosystemManager:
    NAME = "GLOBAL PROFILE ECOSYSTEM"

    def metadata(self) -> dict[str, Any]:
        return get_catalog()

    def validate_profile_reference(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Profile record must be a dictionary.")
        profile_id = record.get("profile_id")
        master_id = record.get("master_id")
        profile_type = record.get("profile_type")
        profile_name = record.get("profile_name")
        if not isinstance(profile_id, str) or not profile_id.strip():
            raise ValueError("Profile requires a non-empty profile_id.")
        if not isinstance(master_id, str) or not master_id.strip():
            raise ValueError("Profile requires its permanent master_id / User ID.")
        if not isinstance(profile_name, str) or not profile_name.strip():
            raise ValueError("Profile requires a non-empty profile_name.")
        if not isinstance(profile_type, str) or profile_type.strip().upper() not in PROFILE_TYPES:
            raise ValueError("Unsupported profile_type.")
        return {
            "profile_id": profile_id.strip(),
            "master_id": master_id.strip(),
            "profile_type": profile_type.strip().upper(),
            "profile_name": profile_name.strip(),
            "identity_link_validated": True,
            "persisted": False,
        }

    def readiness(self) -> dict[str, Any]:
        catalog = get_catalog()
        return {
            "name": self.NAME,
            "architecture_ready": True,
            "metadata_validation_ready": True,
            "runtime_ready": False,
            "production_ready": False,
            "profile_type_count": len(catalog["profile_types"]),
            "capability_count": len(catalog["capabilities"]),
            "status": "ARCHITECTURE_SCAFFOLD",
        }


def get_manager() -> GlobalProfileEcosystemManager:
    return GlobalProfileEcosystemManager()
