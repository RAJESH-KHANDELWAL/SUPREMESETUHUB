"""Structured Governance and Standards domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "governance_and_standards",
  "name": "Governance and Standards",
  "description": "Public policy, regulatory institutions, food/plant/animal standards, compliance, ethics and accountability.",
  "subdomains": [
    {
      "subdomain_id": "agricultural_policy_and_institutions",
      "name": "Agricultural policy and institutions",
      "sequence": 1
    },
    {
      "subdomain_id": "food_standards_and_codex",
      "name": "Food standards and Codex",
      "sequence": 2
    },
    {
      "subdomain_id": "plant_health_and_phytosanitary_standards",
      "name": "Plant health and phytosanitary standards",
      "sequence": 3
    },
    {
      "subdomain_id": "animal_health_and_woah_standards",
      "name": "Animal health and WOAH standards",
      "sequence": 4
    },
    {
      "subdomain_id": "trade_sps_and_tbt_frameworks",
      "name": "Trade SPS and TBT frameworks",
      "sequence": 5
    },
    {
      "subdomain_id": "land_water_and_environmental_governance",
      "name": "Land, water and environmental governance",
      "sequence": 6
    },
    {
      "subdomain_id": "compliance_ethics_and_safeguards",
      "name": "Compliance, ethics and safeguards",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "Codex",
    "IPPC",
    "WOAH",
    "WTO",
    "CBD",
    "UNFCCC"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
