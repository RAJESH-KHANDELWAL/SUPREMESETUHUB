"""Metadata facade for one Google Cloud catalogue entry."""
import json
from pathlib import Path
class GoogleCloudProductManager:
    def __init__(self): self.path=Path(__file__).with_name("manifest.json")
    def manifest(self):
        x=json.loads(self.path.read_text(encoding="utf-8"))
        if x.get("provider")!="GOOGLE_CLOUD" or not x.get("product_id"): raise ValueError("INVALID_GOOGLE_CLOUD_PRODUCT_MANIFEST")
        return x
    def status(self):
        x=self.manifest(); return {"provider":x["provider"],"product_id":x["product_id"],"catalog_status":x["catalog_status"],"live_connection_verified":False}
