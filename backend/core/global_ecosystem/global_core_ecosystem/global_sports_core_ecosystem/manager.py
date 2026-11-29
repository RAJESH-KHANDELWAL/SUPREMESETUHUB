"""Runtime entry point and validation for the Global Sports CORE ecosystem."""
from __future__ import annotations

from typing import Any

from .catalog import get_catalog, get_india_nsf_snapshot, get_sport_categories

ECOSYSTEM_ID = "GLOBAL_SPORTS_CORE"
ECOSYSTEM_NAME = "global_sports_core_ecosystem"
BUSINESS_ADAPTER = (
    "global_bada_business_core_ecosystem."
    "global_sports_service_work_business_core_ecosystem"
)

def ecosystem_manifest() -> dict[str, Any]:
    catalog = get_catalog()
    return {
        "ecosystem_id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "layer": "global_core_ecosystem",
        "classification_levels": catalog["classification_levels"],
        "category_count": catalog["counts"]["sport_categories"],
        "india_nsf_snapshot_count": catalog["counts"]["india_nsf_snapshot"],
        "paired_business_ecosystem": BUSINESS_ADAPTER,
        "provider_operations_enabled": False,
    }

def validate_sport_record(record: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in ("id", "name", "record_type", "source_id", "verification_status"):
        if not isinstance(record.get(field), str) or not record[field].strip():
            errors.append(f"{field} is required")
    if record.get("record_type") not in {"sport", "discipline", "event", "federation"}:
        errors.append("record_type must be sport, discipline, event, or federation")
    return errors

def get_manager() -> "GlobalSportsCoreManager":
    return GlobalSportsCoreManager()

class GlobalSportsCoreManager:
    def get_catalog(self) -> dict[str, Any]:
        return get_catalog()

    def list_categories(self) -> list[dict[str, str]]:
        return get_sport_categories()

    def list_india_federations(self) -> list[dict[str, Any]]:
        return get_india_nsf_snapshot()

    def manifest(self) -> dict[str, Any]:
        return ecosystem_manifest()

    def health(self) -> dict[str, Any]:
        catalog = get_catalog()
        valid_count = sum(
            not validate_sport_record({
                "id": item["id"],
                "name": item["name"],
                "record_type": "federation",
                "source_id": item["source_id"],
                "verification_status": item["verification_status"],
            })
            for item in catalog["india_nsf_snapshot"]
        )
        return {
            "ecosystem_id": ECOSYSTEM_ID,
            "status": "READY" if valid_count == catalog["counts"]["india_nsf_snapshot"] else "DEGRADED",
            "federation_records": valid_count,
            "source_verified": True,
            "provider_operations_enabled": False,
        }
