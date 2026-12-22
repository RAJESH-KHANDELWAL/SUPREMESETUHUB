"""Structured Human and Communities domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "human_and_communities",
  "name": "Human and Communities",
  "description": "Rural livelihoods, labour, communities, inclusion, rights, skills, health and social development.",
  "subdomains": [
    {
      "subdomain_id": "rural_livelihoods_and_income",
      "name": "Rural livelihoods and income",
      "sequence": 1
    },
    {
      "subdomain_id": "agricultural_labour_and_decent_work",
      "name": "Agricultural labour and decent work",
      "sequence": 2
    },
    {
      "subdomain_id": "women_and_youth_in_agriculture",
      "name": "Women and youth in agriculture",
      "sequence": 3
    },
    {
      "subdomain_id": "indigenous_and_local_communities",
      "name": "Indigenous and local communities",
      "sequence": 4
    },
    {
      "subdomain_id": "land_tenure_and_rural_rights",
      "name": "Land tenure and rural rights",
      "sequence": 5
    },
    {
      "subdomain_id": "rural_health_education_and_sanitation",
      "name": "Rural health, education and sanitation",
      "sequence": 6
    },
    {
      "subdomain_id": "migration_and_social_protection",
      "name": "Migration and social protection",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "IFAD",
    "ILO",
    "UNICEF",
    "WHO",
    "World Bank"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
