"""Index of first-class Agriculture CORE domain packages."""
from copy import deepcopy
PACKAGES = [
  {
    "domain_id": "agriculture_and_farming",
    "name": "Agriculture and Farming",
    "package": "agriculture_and_farming_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "food_systems",
    "name": "Food Systems",
    "package": "food_systems_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "natural_resources",
    "name": "Natural Resources",
    "package": "natural_resources_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "water_and_irrigation",
    "name": "Water and Irrigation",
    "package": "water_and_irrigation_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "human_and_communities",
    "name": "Human and Communities",
    "package": "human_and_communities_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "animal_and_livestock",
    "name": "Animal and Livestock",
    "package": "animal_and_livestock_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "fisheries_and_aquaculture",
    "name": "Fisheries and Aquaculture",
    "package": "fisheries_and_aquaculture_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "climate_and_environment",
    "name": "Climate and Environment",
    "package": "climate_and_environment_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "research_and_knowledge",
    "name": "Research and Knowledge",
    "package": "research_and_knowledge_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "technology_and_innovation",
    "name": "Technology and Innovation",
    "package": "technology_and_innovation_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "trade_and_market_access",
    "name": "Trade and Market Access",
    "package": "trade_and_market_access_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  },
  {
    "domain_id": "governance_and_standards",
    "name": "Governance and Standards",
    "package": "governance_and_standards_core_ecosystem",
    "layer": "GLOBAL_CORE",
    "manager": "manager.py",
    "php_manager": "manager.php"
  }
]
def list_domain_packages(): return deepcopy(PACKAGES)
def get_domain_package(domain_id):
    key = str(domain_id).strip().casefold().replace("-", "_")
    return next((deepcopy(x) for x in PACKAGES if x["domain_id"] == key), None)
