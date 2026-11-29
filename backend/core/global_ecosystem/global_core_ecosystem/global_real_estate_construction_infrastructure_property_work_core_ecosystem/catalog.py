"""Provider-neutral real-estate taxonomy and due-diligence framework."""
from copy import deepcopy
ECOSYSTEM_ID="GLOBAL-REAL-ESTATE-CONSTRUCTION-INFRASTRUCTURE-PROPERTY-CORE-ECOSYSTEM"
ASSET_TYPES=("residential","commercial","industrial","agricultural_or_rural","land_or_plot","mixed_use","institutional_or_specialised","infrastructure")
LIFECYCLE_STAGES=("land_acquisition","planning_and_entitlement","design_and_approvals","development_and_construction","marketing_and_leasing","sale_or_transfer","property_management","maintenance_and_renewal","redevelopment_or_disposal")
SERVICE_DOMAINS=("brokerage","property_consultancy","valuation","development","construction","project_management","facility_management","leasing","investment_analysis","title_and_documentation_support","proptech")
DILIGENCE_AREAS=("identity_and_authority_of_parties","ownership_and_title_chain","encumbrances_and_litigation_search","land_use_and_zoning","planning_and_building_approvals","taxes_and_statutory_dues","physical_condition_and_safety","utilities_and_access","occupancy_and_tenancy","project_registration_and_disclosures","agreement_and_payment_schedule")
SOURCES=(
 {"id":"INDIACODE_RERA_2016","publisher":"Government of India, India Code","title":"Real Estate (Regulation and Development) Act, 2016","url":"https://www.indiacode.nic.in/indiacode/bitstream/123456789/2158/1/A201616.pdf","scope_note":"Primary legal source; applicability and state rules require jurisdiction-specific review."},
 {"id":"MOHUA_RERA","publisher":"Ministry of Housing and Urban Affairs","title":"RERA overview","url":"https://www.mohua.gov.in/documents/acts-and-policies/rera-YDM4EzMtQWa"},
 {"id":"RAJASTHAN_RERA_FAQ","publisher":"Rajasthan Real Estate Regulatory Authority","title":"General FAQ","url":"https://rera.rajasthan.gov.in/GeneralFAQ"}
)
CATALOG={"ecosystem_id":ECOSYSTEM_ID,"asset_types":ASSET_TYPES,"lifecycle_stages":LIFECYCLE_STAGES,"service_domains":SERVICE_DOMAINS,"due_diligence_areas":DILIGENCE_AREAS,"sources":SOURCES,"live_property_inventory":False,"legal_advice":False}
def get_catalog(): return deepcopy(CATALOG)
