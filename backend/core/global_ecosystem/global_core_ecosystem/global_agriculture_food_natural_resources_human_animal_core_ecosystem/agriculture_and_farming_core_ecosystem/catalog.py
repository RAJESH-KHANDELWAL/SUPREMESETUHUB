"""Structured Agriculture and Farming domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "agriculture_and_farming",
  "name": "Agriculture and Farming",
  "description": "Crops, seeds, soil preparation, horticulture, protected cultivation, agroforestry, farm operations and primary production.",
  "subdomains": [
    {
      "subdomain_id": "crop_production_and_agronomy",
      "name": "Crop production and agronomy",
      "sequence": 1
    },
    {
      "subdomain_id": "seeds_and_planting_material",
      "name": "Seeds and planting material",
      "sequence": 2
    },
    {
      "subdomain_id": "soil_health_and_fertility",
      "name": "Soil health and fertility",
      "sequence": 3
    },
    {
      "subdomain_id": "horticulture_and_protected_cultivation",
      "name": "Horticulture and protected cultivation",
      "sequence": 4
    },
    {
      "subdomain_id": "farm_management_and_mechanisation",
      "name": "Farm management and mechanisation",
      "sequence": 5
    },
    {
      "subdomain_id": "agroforestry_and_regenerative_agriculture",
      "name": "Agroforestry and regenerative agriculture",
      "sequence": 6
    },
    {
      "subdomain_id": "plant_health_and_integrated_pest_management",
      "name": "Plant health and integrated pest management",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "CGIAR",
    "CIMMYT",
    "IRRI",
    "USDA NASS"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
