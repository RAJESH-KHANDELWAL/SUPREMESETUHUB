"""Hierarchical Agriculture API family registry."""
from copy import deepcopy
from .catalog import list_api_providers

def list_api_family_packages():
 items=[]
 for provider in list_api_providers():
  for family in provider.get("families",[]): items.append({"provider_slug":provider["slug"],"api_family_id":family,"package":f"{family}_api_ecosystem","path":f"{provider['slug']}_api_ecosystem/{family}_api_ecosystem","layer":"GLOBAL_API"})
 return deepcopy(items)
def get_api_family_package(provider_slug,family_id): return next((x for x in list_api_family_packages() if x["provider_slug"]==provider_slug and x["api_family_id"]==family_id),None)
