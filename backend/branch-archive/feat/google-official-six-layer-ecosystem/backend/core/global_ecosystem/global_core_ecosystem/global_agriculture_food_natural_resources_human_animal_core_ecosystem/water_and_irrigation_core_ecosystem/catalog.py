"""Structured Water and Irrigation domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "water_and_irrigation",
  "name": "Water and Irrigation",
  "description": "Freshwater systems, irrigation, hydrology, groundwater, watersheds, water quality and water-use efficiency.",
  "subdomains": [
    {
      "subdomain_id": "irrigation_systems_and_scheduling",
      "name": "Irrigation systems and scheduling",
      "sequence": 1
    },
    {
      "subdomain_id": "surface_water_and_river_basins",
      "name": "Surface water and river basins",
      "sequence": 2
    },
    {
      "subdomain_id": "groundwater_and_aquifers",
      "name": "Groundwater and aquifers",
      "sequence": 3
    },
    {
      "subdomain_id": "water_quality_and_pollution",
      "name": "Water quality and pollution",
      "sequence": 4
    },
    {
      "subdomain_id": "watershed_and_catchment_management",
      "name": "Watershed and catchment management",
      "sequence": 5
    },
    {
      "subdomain_id": "agricultural_water_productivity",
      "name": "Agricultural water productivity",
      "sequence": 6
    },
    {
      "subdomain_id": "drainage_and_salinity",
      "name": "Drainage and salinity",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO AQUASTAT",
    "UN-Water",
    "USGS",
    "WMO",
    "FAO WaPOR"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
