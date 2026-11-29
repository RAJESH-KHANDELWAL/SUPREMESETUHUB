"""Public manager and validation boundary for the care-economy CORE layer."""
from __future__ import annotations
from typing import Any
from .catalog import ECOSYSTEM_ID, get_catalog, list_care_types

class HomemakerCaretakerCoreManager:
    ecosystem_id = ECOSYSTEM_ID

    def catalog(self) -> dict[str, Any]:
        return get_catalog()

    def list_care_types(self) -> list[dict[str, Any]]:
        return list_care_types()

    def validate_care_profile(self, record: dict[str, Any]) -> list[str]:
        errors=[]
        for field in ("id","name","care_type","work_arrangement","source"):
            if not record.get(field):
                errors.append(f"missing required field: {field}")
        care_types={item["id"] for item in list_care_types()}
        arrangements=set(get_catalog()["work_arrangements"])
        if record.get("care_type") and record["care_type"] not in care_types:
            errors.append("unsupported care_type")
        if record.get("work_arrangement") and record["work_arrangement"] not in arrangements:
            errors.append("unsupported work_arrangement")
        if record.get("is_provider_listing") and not record.get("verification_status"):
            errors.append("provider listings require verification_status")
        return errors

def get_manager() -> HomemakerCaretakerCoreManager:
    return HomemakerCaretakerCoreManager()

__all__=["HomemakerCaretakerCoreManager","get_manager"]
