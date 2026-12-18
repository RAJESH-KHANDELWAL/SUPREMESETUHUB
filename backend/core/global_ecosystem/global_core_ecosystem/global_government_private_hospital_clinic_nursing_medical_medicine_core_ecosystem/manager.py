"""Manager for the global public/private healthcare CORE ecosystem."""
from pathlib import Path
from typing import Any

ECOSYSTEM_NAME = "global_government_private_hospital_clinic_nursing_medical_medicine_core_ecosystem"
DOMAINS = ["government_health_ministries_departments","public_government_hospitals","private_hospitals","community_primary_health_centres","clinics_medical_practices","nursing_homes_long_term_care","doctors_physicians_specialists","nursing_midwifery_care","pharmacy_medicines_vaccines","medical_devices_equipment_supplies","medical_laboratories_diagnostics_imaging","emergency_ambulance_trauma_services","public_health_prevention_epidemiology","medical_education_research_training","health_insurance_regulation_accreditation","digital_health_telemedicine_health_records","blood_banks_transfusion_services"]

def ecosystem_manifest() -> dict[str, Any]:
    return {"name": ECOSYSTEM_NAME, "layer": "global_core_ecosystem",
            "sectors": ["government", "private"],
            "institution_types": ["public_hospital", "private_hospital", "clinic", "medical_practice", "nursing_home", "primary_health_centre"],
            "domains": list(DOMAINS),
            "paired_business_ecosystem": "global_government_private_hospital_clinic_nursing_medical_medicine_service_work_business_core_ecosystem",
            "source_policy": "authoritative_or_verified_sources_only"}

def validate_domain_record(record: dict[str, Any]) -> list[str]:
    required = ("id", "name", "sector", "jurisdiction", "source", "verification_status")
    errors = [f"missing required field: {key}" for key in required if not record.get(key)]
    if record.get("sector") and record["sector"] not in {"government", "private", "mixed", "nonprofit"}:
        errors.append("unsupported healthcare sector")
    return errors
