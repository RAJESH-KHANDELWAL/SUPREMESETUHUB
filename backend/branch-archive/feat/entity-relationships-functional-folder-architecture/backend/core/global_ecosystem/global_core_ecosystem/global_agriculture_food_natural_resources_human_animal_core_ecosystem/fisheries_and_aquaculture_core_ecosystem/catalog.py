"""Structured Fisheries and Aquaculture domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "fisheries_and_aquaculture",
  "name": "Fisheries and Aquaculture",
  "description": "Marine and inland fisheries, aquaculture, aquatic genetic resources and sustainable aquatic ecosystems.",
  "subdomains": [
    {
      "subdomain_id": "marine_capture_fisheries",
      "name": "Marine capture fisheries",
      "sequence": 1
    },
    {
      "subdomain_id": "inland_capture_fisheries",
      "name": "Inland capture fisheries",
      "sequence": 2
    },
    {
      "subdomain_id": "aquaculture_production_systems",
      "name": "Aquaculture production systems",
      "sequence": 3
    },
    {
      "subdomain_id": "aquatic_animal_health_and_biosecurity",
      "name": "Aquatic animal health and biosecurity",
      "sequence": 4
    },
    {
      "subdomain_id": "fisheries_management_and_stock_assessment",
      "name": "Fisheries management and stock assessment",
      "sequence": 5
    },
    {
      "subdomain_id": "aquatic_habitats_and_ecosystems",
      "name": "Aquatic habitats and ecosystems",
      "sequence": 6
    },
    {
      "subdomain_id": "seafood_value_chains_and_traceability",
      "name": "Seafood value chains and traceability",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "WOAH",
    "NOAA",
    "CGIAR",
    "CBD"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
