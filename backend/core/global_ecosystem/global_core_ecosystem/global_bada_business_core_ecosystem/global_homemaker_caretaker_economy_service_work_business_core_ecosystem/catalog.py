"""Commercial service taxonomy; contains no invented providers or prices."""
from copy import deepcopy

ECOSYSTEM_ID="GLOBAL-BADA-BUSINESS-HOMEMAKER-CARETAKER-SERVICE-WORK-BUSINESS-CORE-ECOSYSTEM"
GLOBAL_CORE_ID="GLOBAL-HOMEMAKER-CARETAKER-ECONOMY-CORE-ECOSYSTEM"
SERVICE_LINES=(
 {"id":"HOUSEHOLD_SUPPORT","name":"Household support","examples":["cleaning","laundry","meal preparation","household organization"],"qualification_gate":"task_and_site_risk_review"},
 {"id":"CHILDCARE","name":"Childcare services","examples":["in-home childcare","after-school supervision","day-care operations"],"qualification_gate":"child_safeguarding_and_local_licensing_review"},
 {"id":"OLDER_PERSON_SUPPORT","name":"Older-person support","examples":["companionship","daily-living assistance","non-clinical home support"],"qualification_gate":"safeguarding_and_scope_of_practice_review"},
 {"id":"DISABILITY_SUPPORT","name":"Disability support","examples":["daily-living assistance","community participation support","accessible household support"],"qualification_gate":"person_led_plan_and_accessibility_review"},
 {"id":"CARE_COORDINATION","name":"Care coordination","examples":["appointment coordination","family care scheduling","care handover administration"],"qualification_gate":"consent_and_data_protection_review"},
)
BUSINESS_MODELS=("independent_self_employment","direct_household_employment","service_agency","cooperative_or_social_enterprise","subscription_or_membership","marketplace_intermediation","community_nonprofit")
WORK_ROLES=("homemaker","domestic_worker","household_manager","childcare_worker","caregiver","personal_support_worker","elder_companion","care_coordinator","service_supervisor","agency_operator")
MINIMUM_CONTROLS=("identity_and_reference_checks_as_lawfully_permitted","written_scope_and_service_agreement","transparent_fee_and_cancellation_terms","worker_safety_and_fair_working_conditions","recipient_consent_and_safeguarding","privacy_and_minimum_data_collection","incident_escalation_and_complaints","insurance_and_licensing_review_where_applicable")
CATALOG={"ecosystem_id":ECOSYSTEM_ID,"global_core_dependency":GLOBAL_CORE_ID,"service_lines":SERVICE_LINES,"business_models":BUSINESS_MODELS,"work_roles":WORK_ROLES,"minimum_operational_controls":MINIMUM_CONTROLS,"provider_records":[],"pricing_records":[],"live_marketplace_connected":False}

def get_catalog():
    return deepcopy(CATALOG)
