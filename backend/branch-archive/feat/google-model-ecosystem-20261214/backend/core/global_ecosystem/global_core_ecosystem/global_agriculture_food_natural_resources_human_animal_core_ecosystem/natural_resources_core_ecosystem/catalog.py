"""Structured Natural Resources domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "natural_resources",
  "name": "Natural Resources",
  "description": "Land, soils, forests, biodiversity, ecosystems, minerals and sustainable resource stewardship.",
  "subdomains": [
    {
      "subdomain_id": "land_use_and_land_cover",
      "name": "Land use and land cover",
      "sequence": 1
    },
    {
      "subdomain_id": "soils_and_soil_carbon",
      "name": "Soils and soil carbon",
      "sequence": 2
    },
    {
      "subdomain_id": "forests_and_forest_resources",
      "name": "Forests and forest resources",
      "sequence": 3
    },
    {
      "subdomain_id": "biodiversity_and_genetic_resources",
      "name": "Biodiversity and genetic resources",
      "sequence": 4
    },
    {
      "subdomain_id": "ecosystem_services_and_restoration",
      "name": "Ecosystem services and restoration",
      "sequence": 5
    },
    {
      "subdomain_id": "mineral_and_extractive_resources",
      "name": "Mineral and extractive resources",
      "sequence": 6
    },
    {
      "subdomain_id": "protected_areas_and_conservation",
      "name": "Protected areas and conservation",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "UNEP",
    "CBD",
    "GBIF",
    "Copernicus"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
