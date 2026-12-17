"""Structured Technology and Innovation domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "technology_and_innovation",
  "name": "Technology and Innovation",
  "description": "Digital agriculture, machinery, sensors, AI, biotechnology, remote sensing and precision-farming systems.",
  "subdomains": [
    {
      "subdomain_id": "precision_agriculture_and_remote_sensing",
      "name": "Precision agriculture and remote sensing",
      "sequence": 1
    },
    {
      "subdomain_id": "agricultural_machinery_and_robotics",
      "name": "Agricultural machinery and robotics",
      "sequence": 2
    },
    {
      "subdomain_id": "iot_sensors_and_telemetry",
      "name": "IoT sensors and telemetry",
      "sequence": 3
    },
    {
      "subdomain_id": "ai_analytics_and_decision_support",
      "name": "AI, analytics and decision support",
      "sequence": 4
    },
    {
      "subdomain_id": "biotechnology_and_bioinformatics",
      "name": "Biotechnology and bioinformatics",
      "sequence": 5
    },
    {
      "subdomain_id": "digital_platforms_and_interoperability",
      "name": "Digital platforms and interoperability",
      "sequence": 6
    },
    {
      "subdomain_id": "traceability_and_digital_identity",
      "name": "Traceability and digital identity",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "FAO",
    "NASA",
    "Copernicus",
    "CGIAR",
    "USDA"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
