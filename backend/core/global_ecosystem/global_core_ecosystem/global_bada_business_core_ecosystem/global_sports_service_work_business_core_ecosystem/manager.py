"""Manager for sports SERVICE / WORK / BUSINESS capabilities."""
from __future__ import annotations
from typing import Any
from .catalog import CORE_ECOSYSTEM_ID, get_catalog

ECOSYSTEM_ID = "GLOBAL_SPORTS_SERVICE_WORK_BUSINESS"

def ecosystem_manifest() -> dict[str, Any]:
    catalog=get_catalog()
    return {
        "ecosystem_id":ECOSYSTEM_ID,
        "name":"global_sports_service_work_business_core_ecosystem",
        "layer":"global_bada_business_core_ecosystem",
        "depends_on":CORE_ECOSYSTEM_ID,
        "core_sport_category_count":len(catalog["core_sport_categories"]),
        "service_domain_count":len(catalog["service_domains"]),
        "work_role_count":len(catalog["work_roles"]),
        "business_model_count":len(catalog["business_models"]),
        "provider_directory_status":catalog["provider_directory_status"],
    }

def validate_business_record(record: dict[str, Any]) -> list[str]:
    errors=[]
    for field in ("id","name","record_type","source_id","verification_status"):
        if not isinstance(record.get(field),str) or not record[field].strip():
            errors.append(f"{field} is required")
    if record.get("record_type") not in {"service","work_role","business_model","provider","product","facility"}:
        errors.append("record_type is not supported")
    if record.get("record_type")=="provider":
        for field in ("legal_name","country_code","official_source_url"):
            if not isinstance(record.get(field),str) or not record[field].strip():
                errors.append(f"{field} is required for provider records")
    return errors

def get_manager() -> "GlobalSportsBusinessManager":
    return GlobalSportsBusinessManager()

class GlobalSportsBusinessManager:
    def get_catalog(self) -> dict[str, Any]:
        return get_catalog()
    def manifest(self) -> dict[str, Any]:
        return ecosystem_manifest()
    def health(self) -> dict[str, Any]:
        catalog=get_catalog()
        healthy=bool(catalog["core_sport_categories"] and catalog["service_domains"] and catalog["work_roles"] and catalog["business_models"])
        return {
            "ecosystem_id":ECOSYSTEM_ID,
            "status":"READY" if healthy else "DEGRADED",
            "depends_on":CORE_ECOSYSTEM_ID,
            "core_dependency_loaded":bool(catalog["core_sport_categories"]),
            "provider_operations_enabled":False,
        }
