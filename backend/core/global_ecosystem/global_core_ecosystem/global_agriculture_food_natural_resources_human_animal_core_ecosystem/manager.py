"""Canonical manager for the global Agriculture/Food/Natural Resources CORE."""
from .catalog import get_catalog
from .domain_package_catalog import list_domain_packages, get_domain_package
from .hierarchical_package_registry import list_subdomain_packages, get_subdomain_package
from .module_service import AgricultureDomainService
from .official_domain_catalog import get_official_inventory, list_fao_thematic_areas, list_faostat_domains
from .institution_standards_catalog import list_institutions, list_standards, get_institution, get_register_summary
from .orchestrator import AgricultureCoreOrchestrator
from .service import AgricultureCoreService
class AgricultureFoodNaturalResourcesHumanAnimalCoreManager:
 NAME="GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM"
 ECOSYSTEM_ID="GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM"
 def __init__(self): self._orchestrator=AgricultureCoreOrchestrator(); self._domains=AgricultureDomainService(); self._service=AgricultureCoreService()
 def status(self): return self._service.status()
 def health(self): return self._orchestrator.health()
 def list_domains(self): return self._domains.list_domains()
 def get_domain(self,domain_id): return self._domains.get_domain(domain_id)
 def list_official_fao_thematic_areas(self): return list_fao_thematic_areas()
 def list_official_faostat_domains(self): return list_faostat_domains()
 def list_official_institutions(self,domain_id=None): return list_institutions(domain_id)
 def get_official_institution(self,slug): return get_institution(slug)
 def list_official_standards(self,domain_id=None): return list_standards(domain_id)
 def official_inventory(self): return {**get_official_inventory(),**get_register_summary()}
 def dependency_map(self): return self._orchestrator.dependency_map()
 def catalog(self): return get_catalog()
 def list_domain_packages(self): return list_domain_packages()
 def get_domain_package(self,domain_id): return get_domain_package(domain_id)
 def list_subdomain_packages(self): return list_subdomain_packages()
 def get_subdomain_package(self,domain_id,subdomain_id): return get_subdomain_package(domain_id,subdomain_id)
def get_manager(): return AgricultureFoodNaturalResourcesHumanAnimalCoreManager()
__all__=["AgricultureFoodNaturalResourcesHumanAnimalCoreManager","get_manager"]
