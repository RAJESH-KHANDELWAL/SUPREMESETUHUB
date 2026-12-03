"""Read-only registry service for Global Database API; no provider calls."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REGISTRY=json.loads((ROOT/"official_api_registry.json").read_text(encoding="utf-8"))
class EcosystemService:
    ECOSYSTEM_ID="global-database"
    ECOSYSTEM_NAME="GLOBAL DATABASE API ECOSYSTEM"
    VERSION="2.0.0"
    # Preserve the historical class-level catalog contract while using the canonical registry.
    PROVIDERS=tuple(REGISTRY["providers"])
    def get_status(self):
        return {"success":True,"ecosystem_id":self.ECOSYSTEM_ID,"ecosystem_name":self.ECOSYSTEM_NAME,"version":self.VERSION,"status":"catalog_available","implementation_status":"METADATA_ONLY","live_connection_verified":False,"provider_count":len(self.PROVIDERS),"official_documentation_references":REGISTRY["official_documentation_references"],"not_verified_count":REGISTRY["not_verified_count"],"timestamp":datetime.now(timezone.utc).isoformat()}
    def list_providers(self):
        return {"success":True,"ecosystem_id":self.ECOSYSTEM_ID,"count":len(self.PROVIDERS),"providers":list(self.PROVIDERS)}
    def get_provider(self,provider_id: str):
        key=provider_id.strip().casefold(); return next((p for p in self.PROVIDERS if p["provider_id"]==key),None)
    def search_providers(self,query: str):
        term=query.strip().casefold(); return [p for p in self.PROVIDERS if term in p["provider_id"] or term in p["provider_name"].casefold() or term in p["technology_family"].casefold() or term in p["products"].casefold()]
