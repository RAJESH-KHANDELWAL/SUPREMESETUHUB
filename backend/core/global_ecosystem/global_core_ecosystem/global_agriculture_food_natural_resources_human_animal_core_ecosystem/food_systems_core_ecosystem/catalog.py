"""Structured Food Systems domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "food_systems",
  "name": "Food Systems",
  "description": "Food security, nutrition, food safety, processing, storage, distribution, consumption and food-system resilience.",
  "subdomains": [
    {
      "subdomain_id": "food_security_and_availability",
      "name": "Food security and availability",
      "sequence": 1
    },
    {
      "subdomain_id": "nutrition_and_dietary_quality",
      "name": "Nutrition and dietary quality",
      "sequence": 2
    },
    {
      "subdomain_id": "food_safety_and_contaminants",
      "name": "Food safety and contaminants",
      "sequence": 3
    },
    {
      "subdomain_id": "food_processing_and_manufacturing",
      "name": "Food processing and manufacturing",
      "sequence": 4
    },
    {
      "subdomain_id": "food_storage_and_cold_chains",
      "name": "Food storage and cold chains",
      "sequence": 5
    },
    {
      "subdomain_id": "food_loss_and_waste",
      "name": "Food loss and waste",
      "sequence": 6
    },
    {
      "subdomain_id": "food_retail_and_distribution",
      "name": "Food retail and distribution",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "WHO",
    "WFP",
    "Codex Alimentarius Commission",
    "USDA FoodData Central"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
