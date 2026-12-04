"""Google Cloud official product catalogue manager."""
import json
from pathlib import Path
class GoogleCloudOfficialCatalogManager:
 def __init__(self,root=None): self.root=Path(root) if root else Path(__file__).parent/"products"
 def list_products(self):
  return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(self.root.glob("*/**/manifest.json"))]
 def get_product(self,product_id): return next((x for x in self.list_products() if x["product_id"]==product_id),None)
 def status(self): return {"provider":"GOOGLE_CLOUD","documented_product_entry_count":len(self.list_products()),"marketing_catalog_claim":"150+","source_url":"https://docs.cloud.google.com/docs/product-list","source_updated":"2026-11-02","is_complete_commercial_catalog":False,"live_fetch_performed":False}
