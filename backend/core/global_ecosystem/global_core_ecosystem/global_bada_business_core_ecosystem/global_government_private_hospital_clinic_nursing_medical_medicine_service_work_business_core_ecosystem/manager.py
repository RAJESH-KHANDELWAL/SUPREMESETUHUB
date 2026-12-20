"""Manager for healthcare service, work and business operations."""
from typing import Any

ECOSYSTEM_NAME = "global_government_private_hospital_clinic_nursing_medical_medicine_service_work_business_core_ecosystem"
CORE_DEPENDENCY = "global_government_private_hospital_clinic_nursing_medical_medicine_core_ecosystem"
DOMAINS = ["government_hospital_service_operations","private_hospital_business_operations","clinic_medical_practice_services","nursing_home_patient_care_services","doctors_specialist_consultation_services","nursing_midwifery_staffing_work","pharmacy_medicine_retail_distribution","medicine_manufacturing_supply_chain","medical_equipment_devices_supply_business","laboratory_diagnostics_imaging_services","ambulance_emergency_patient_transport","home_healthcare_caregiving_services","telemedicine_digital_health_services","hospital_facility_housekeeping_food_security_maintenance","healthcare_jobs_careers_recruitment_training","health_insurance_billing_claims_administration","medical_research_clinical_trials_education","healthcare_consulting_quality_compliance"]

def ecosystem_manifest() -> dict[str, Any]:
    return {"name": ECOSYSTEM_NAME, "layer": "global_bada_business_core_ecosystem",
            "depends_on": CORE_DEPENDENCY, "sectors": ["government", "private"],
            "activity_types": ["service", "work", "employment", "operations", "business"],
            "domains": list(DOMAINS), "record_policy": "verified_sources_only"}

def validate_business_record(record: dict[str, Any]) -> list[str]:
    required = ("id", "name", "activity_type", "sector", "jurisdiction", "source", "verification_status")
    errors = [f"missing required field: {key}" for key in required if not record.get(key)]
    if record.get("sector") and record["sector"] not in {"government", "private", "nonprofit", "mixed"}:
        errors.append("unsupported healthcare sector")
    if record.get("activity_type") and record["activity_type"] not in {"service", "work", "employment", "operations", "business"}:
        errors.append("unsupported healthcare activity type")
    return errors
