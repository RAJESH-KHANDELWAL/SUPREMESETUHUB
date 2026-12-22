"""Structured Animal and Livestock domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "animal_and_livestock",
  "name": "Animal and Livestock",
  "description": "Livestock production, animal health, welfare, genetics, feed, veterinary systems and One Health.",
  "subdomains": [
    {
      "subdomain_id": "livestock_production_systems",
      "name": "Livestock production systems",
      "sequence": 1
    },
    {
      "subdomain_id": "animal_health_and_disease_surveillance",
      "name": "Animal health and disease surveillance",
      "sequence": 2
    },
    {
      "subdomain_id": "veterinary_services_and_medicines",
      "name": "Veterinary services and medicines",
      "sequence": 3
    },
    {
      "subdomain_id": "animal_welfare_and_husbandry",
      "name": "Animal welfare and husbandry",
      "sequence": 4
    },
    {
      "subdomain_id": "feed_fodder_and_nutrition",
      "name": "Feed, fodder and nutrition",
      "sequence": 5
    },
    {
      "subdomain_id": "animal_genetics_and_breeding",
      "name": "Animal genetics and breeding",
      "sequence": 6
    },
    {
      "subdomain_id": "antimicrobial_resistance_and_one_health",
      "name": "Antimicrobial resistance and One Health",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "WOAH",
    "WHO",
    "USDA APHIS",
    "CGIAR"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
