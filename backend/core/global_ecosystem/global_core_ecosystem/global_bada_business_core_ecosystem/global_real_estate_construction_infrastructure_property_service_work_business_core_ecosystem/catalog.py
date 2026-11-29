"""Real-estate commercial capability taxonomy; no fabricated inventory or prices."""
from copy import deepcopy
ECOSYSTEM_ID="GLOBAL-BADA-BUSINESS-REAL-ESTATE-CONSTRUCTION-INFRASTRUCTURE-PROPERTY-CORE-ECOSYSTEM"
GLOBAL_CORE_ID="GLOBAL-REAL-ESTATE-CONSTRUCTION-INFRASTRUCTURE-PROPERTY-CORE-ECOSYSTEM"
BUSINESS_LINES=(
 {"id":"BROKERAGE_CONSULTANCY","name":"Brokerage and consultancy","services":["buyer_representation","seller_representation","tenant_representation","landlord_representation","property_search_and_shortlisting"]},
 {"id":"DEVELOPMENT_CONSTRUCTION","name":"Development and construction","services":["feasibility_coordination","project_development","construction_management","contractor_coordination"]},
 {"id":"PROPERTY_MANAGEMENT","name":"Property management","services":["rent_collection_administration","tenant_coordination","maintenance_coordination","facility_operations"]},
 {"id":"LAND_PLOT","name":"Land and plot services","services":["land_due_diligence_coordination","plot_marketing","land_use_record_review"]},
 {"id":"INVESTMENT_FINANCE","name":"Real-estate investment support","services":["investment_research","cash_flow_modeling","risk_disclosure","portfolio_reporting"]},
 {"id":"LEGAL_DOCUMENTATION_SUPPORT","name":"Legal and documentation coordination","services":["document_collection","registration_process_coordination","professional_referral"]},
 {"id":"PROPTECH","name":"Property technology","services":["listing_software","crm_and_lead_management","property_data_workflows"]},
)
BUSINESS_MODELS=("brokerage_agency","independent_consultancy","developer_or_promoter","construction_contractor","property_management_company","facility_management_provider","investment_firm","proptech_platform")
REQUIRED_DISCLOSURES=("source_and_last_verified_date","jurisdiction_and_exact_location","ownership_or_authority_evidence_status","property_condition_and_known_material_defects","price_or_rent_basis_and_inclusions","fees_commissions_and_conflicts","regulatory_registration_status_where_applicable","advertising_claims_and_limitations")
CATALOG={"ecosystem_id":ECOSYSTEM_ID,"global_core_dependency":GLOBAL_CORE_ID,"business_lines":BUSINESS_LINES,"business_models":BUSINESS_MODELS,"listing_disclosures":REQUIRED_DISCLOSURES,"property_listings":[],"provider_directory":[],"live_transactions_enabled":False,"legal_or_title_certification":False}
def get_catalog(): return deepcopy(CATALOG)
