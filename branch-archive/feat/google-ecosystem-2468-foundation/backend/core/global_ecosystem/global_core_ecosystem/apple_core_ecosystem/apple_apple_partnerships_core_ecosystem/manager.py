"""Apple Core offering family catalog manager (shared implementation)."""
import json
from pathlib import Path
from typing import Any
INVENTORY=Path(__file__).resolve().parents[1]/"official_offerings_inventory.json"
ID=Path(__file__).resolve().parent.name.removeprefix("apple_").removesuffix("_core_ecosystem")
class AppleCoreOfferingManager:
 def get_offering(self)->dict[str,Any]:
  data=json.loads(INVENTORY.read_text(encoding="utf-8"))
  for cat in data.get("categories",[]):
   for item in cat.get("items",[]):
    if item.get("id")==ID:return item
  raise LookupError("Missing Apple Core offering: "+ID)
 def status(self)->dict[str,Any]:
  item=self.get_offering();return {"success":True,"provider":"Apple","id":ID,"name":item.get("name"),"kind":item.get("kind"),"official_source_url":item.get("official_source_url"),"regional_availability":item.get("regional_availability"),"lifecycle_status":item.get("lifecycle_status"),"api_relationship":item.get("api_relationship"),"catalog_only":True,"live_connection_verified":False,"api_calls_performed":0}
def get_manager()->AppleCoreOfferingManager:return AppleCoreOfferingManager()
