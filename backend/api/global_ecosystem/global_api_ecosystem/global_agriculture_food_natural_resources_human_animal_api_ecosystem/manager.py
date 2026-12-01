"""Read-only discovery manager for the global Agriculture API ecosystem."""
from .catalog import list_api_providers,get_api_provider,list_api_families,get_api_family,get_api_inventory_summary
from .hierarchical_api_registry import list_api_family_packages,get_api_family_package
class AgricultureFoodNaturalResourcesHumanAnimalApiManager:
 NAME="GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL API ECOSYSTEM"
 SUBJECT_NAME="GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL"
 CORE_ECOSYSTEM_ID="GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM"
 ECOSYSTEM_ID="GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM"
 def status(self): return {"ecosystem_id":self.ECOSYSTEM_ID,"core_ecosystem_id":self.CORE_ECOSYSTEM_ID,"subject_name":self.SUBJECT_NAME,**get_api_inventory_summary(),"live_connection_verified":False,"requests_enabled":False,"catalogue_only":True}
 def list_providers(self): return list_api_providers()
 def get_provider(self,slug): return get_api_provider(slug)
 def list_families(self): return list_api_families()
 def get_family(self,provider_slug,family_slug): return get_api_family(provider_slug,family_slug)
 def inventory_summary(self): return get_api_inventory_summary()
 def list_api_family_packages(self): return list_api_family_packages()
 def get_api_family_package(self,provider_slug,family_id): return get_api_family_package(provider_slug,family_id)
def get_manager(): return AgricultureFoodNaturalResourcesHumanAnimalApiManager()
__all__=["AgricultureFoodNaturalResourcesHumanAnimalApiManager","get_manager"]
