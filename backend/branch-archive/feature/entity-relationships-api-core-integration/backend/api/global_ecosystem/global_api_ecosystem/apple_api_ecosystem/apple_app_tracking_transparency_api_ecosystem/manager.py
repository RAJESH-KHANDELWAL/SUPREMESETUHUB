"""Apple API family catalog manager (shared inventory-backed implementation)."""
import json
from pathlib import Path
from typing import Any
INVENTORY=Path(__file__).resolve().parents[1]/"official_api_inventory.json"
ID=Path(__file__).resolve().parent.name.removeprefix("apple_").removesuffix("_api_ecosystem")
class AppleAPIFamilyManager:
 def get_family(self)->dict[str,Any]:
  data=json.loads(INVENTORY.read_text(encoding="utf-8"))
  for item in data.get("entries",[]):
   if item.get("id")==ID:return item
  raise LookupError("Missing Apple API inventory family: "+ID)
 def status(self)->dict[str,Any]:
  item=self.get_family();return {"success":True,"provider":"Apple","id":ID,"name":item.get("name"),"kind":item.get("kind"),"official_docs":item.get("official_docs"),"transport":item.get("transport"),"status":item.get("status"),"catalog_only":True,"live_connection_verified":False,"api_calls_performed":0}
def get_manager()->AppleAPIFamilyManager:return AppleAPIFamilyManager()
