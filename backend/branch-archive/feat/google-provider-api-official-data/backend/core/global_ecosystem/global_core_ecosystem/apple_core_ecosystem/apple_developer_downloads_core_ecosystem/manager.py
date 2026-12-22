"""Apple Core family catalog manager; resolves prefixed inventory IDs."""
import json
from pathlib import Path
from typing import Any
INVENTORY=Path(__file__).resolve().parents[1]/"official_offerings_inventory.json"
SLUG=Path(__file__).resolve().parent.name.removeprefix("apple_").removesuffix("_core_ecosystem"
)
CANDIDATES={SLUG,"apple_"+SLUG}
class AppleCoreOfferingManager:
 def get_offering(self)->dict[str,Any]:
  data=json.loads(INVENTORY.read_text(encoding="utf-8"))
  for category in data.get("categories",[]):
   for item in category.get("items",[]):
    if item.get("id") in CANDIDATES:return item
  raise LookupError("Apple Core offering missing: "+SLUG)
 def status(self)->dict[str,Any]:
  item=self.get_offering();return {"success":True,"provider":"Apple","offering_id":item.get("id"),"name":item.get("name"),"kind":item.get("kind"),"official_source_url":item.get("official_source_url"),"regional_availability":item.get("regional_availability"),"lifecycle_status":item.get("lifecycle_status"),"api_relationship":item.get("api_relationship"),"catalog_only":True,"live_connection_verified":False,"api_calls_performed":0}
def get_manager()->AppleCoreOfferingManager:return AppleCoreOfferingManager()
