"""Root manager for the Global Entity Relationships API Ecosystem."""
from __future__ import annotations
from importlib import import_module
from typing import Any
from .category_loader import list_categories

class GlobalEntityRelationshipsAPIManager:
    def categories(self) -> list[dict[str, Any]]:
        result=[]
        for item in list_categories():
            key=item.get("category_key") or item.get("key")
            if not key: continue
            folder=key if key=="adult_industry_relationship_taxonomy" else key+"_ecosystem"
            try:
                module=import_module(f".{folder}.manager",__package__)
                result.append(module.get_manager().status())
            except (ImportError,AttributeError,LookupError):
                result.append({"category_key":key,"available":False})
        return result
    def status(self) -> dict[str, Any]:
        records=self.categories()
        return {"success":True,"ecosystem_id":"GLOBAL-ENTITY-RELATIONSHIPS-API-ECOSYSTEM","category_count":len(records),"categories_with_data_managers":sum(bool(x.get("success")) for x in records),"write_api_enabled":False,"authentication_middleware_connected":False,"live_external_integration_verified":False}
    def catalog(self, category_key: str) -> dict[str, Any]:
        folder=category_key if category_key=="adult_industry_relationship_taxonomy" else category_key+"_ecosystem"
        module=import_module(f".{folder}.manager",__package__)
        return module.get_manager().catalog()

def get_manager() -> GlobalEntityRelationshipsAPIManager:
    return GlobalEntityRelationshipsAPIManager()
