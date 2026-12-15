"""ENGINE-local capability service; no dependency on the CORE runtime."""
from __future__ import annotations
from typing import Any
from .catalog import ECOSYSTEM_ID, PARENT_ECOSYSTEM_ID, CANONICAL_SOURCE_PACKAGE, list_capabilities, get_capability
from .governance import validate_record, is_publishable

class GlobalBadaBusinessCulturalServiceWorkBusinessEngine:
    NAME = "GLOBAL BADA BUSINESS | CULTURE SERVICE WORK BUSINESS ENGINE"
    ecosystem_id = ECOSYSTEM_ID

    def status(self) -> dict[str, Any]:
        return {
            "ecosystem_id": ECOSYSTEM_ID,
            "parent_id": PARENT_ECOSYSTEM_ID,
            "canonical_source_package": CANONICAL_SOURCE_PACKAGE,
            "layer": "ENGINE",
            "status": "FOUNDATION_READY",
            "capability_count": len(list_capabilities()),
            "domains": ["SERVICE", "WORK", "BUSINESS"],
            "live_listings": False,
            "transactions": False,
            "source_taxonomy_reused": True,
        }

    def catalogue(self, domain: str | None = None) -> list[dict[str, Any]]:
        return list_capabilities(domain)

    def capability(self, capability_id: str) -> dict[str, Any] | None:
        return get_capability(capability_id)

    def validate(self, record: Any) -> list[str]:
        return validate_record(record)

    def can_publish(self, record: Any) -> bool:
        return is_publishable(record)
