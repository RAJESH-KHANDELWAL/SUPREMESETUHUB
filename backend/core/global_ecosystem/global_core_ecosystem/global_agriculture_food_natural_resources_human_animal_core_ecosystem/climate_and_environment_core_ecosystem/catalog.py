"""Structured Climate and Environment domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "climate_and_environment",
  "name": "Climate and Environment",
  "description": "Climate observations, adaptation, mitigation, emissions, hazards, environmental monitoring and resilience.",
  "subdomains": [
    {
      "subdomain_id": "weather_and_climate_observations",
      "name": "Weather and climate observations",
      "sequence": 1
    },
    {
      "subdomain_id": "climate_adaptation_and_resilience",
      "name": "Climate adaptation and resilience",
      "sequence": 2
    },
    {
      "subdomain_id": "agrifood_greenhouse_gas_emissions",
      "name": "Agrifood greenhouse-gas emissions",
      "sequence": 3
    },
    {
      "subdomain_id": "disaster_risk_and_early_warning",
      "name": "Disaster risk and early warning",
      "sequence": 4
    },
    {
      "subdomain_id": "environmental_impact_and_safeguards",
      "name": "Environmental impact and safeguards",
      "sequence": 5
    },
    {
      "subdomain_id": "drought_flood_and_heat_stress",
      "name": "Drought, flood and heat stress",
      "sequence": 6
    },
    {
      "subdomain_id": "carbon_land_and_ecosystem_accounting",
      "name": "Carbon, land and ecosystem accounting",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "WMO",
    "UNFCCC",
    "UNEP",
    "NASA",
    "NOAA",
    "Copernicus"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
