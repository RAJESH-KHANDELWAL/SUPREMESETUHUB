"""Structured Research and Knowledge domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "research_and_knowledge",
  "name": "Research and Knowledge",
  "description": "Agricultural research, extension, education, evidence, knowledge systems and scientific collaboration.",
  "subdomains": [
    {
      "subdomain_id": "agricultural_research_and_development",
      "name": "Agricultural research and development",
      "sequence": 1
    },
    {
      "subdomain_id": "research_institutions_and_networks",
      "name": "Research institutions and networks",
      "sequence": 2
    },
    {
      "subdomain_id": "extension_and_advisory_services",
      "name": "Extension and advisory services",
      "sequence": 3
    },
    {
      "subdomain_id": "open_scientific_literature_and_repositories",
      "name": "Open scientific literature and repositories",
      "sequence": 4
    },
    {
      "subdomain_id": "field_trials_and_experimental_evidence",
      "name": "Field trials and experimental evidence",
      "sequence": 5
    },
    {
      "subdomain_id": "education_training_and_capacity_building",
      "name": "Education, training and capacity building",
      "sequence": 6
    },
    {
      "subdomain_id": "indigenous_and_local_knowledge",
      "name": "Indigenous and local knowledge",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "CGIAR",
    "FAO AGRIS",
    "CIMMYT",
    "IRRI",
    "World Bank"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
