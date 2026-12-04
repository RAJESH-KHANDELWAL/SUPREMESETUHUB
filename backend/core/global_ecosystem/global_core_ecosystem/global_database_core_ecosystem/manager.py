"""Canonical read-only manager for Global Database CORE."""
from __future__ import annotations
import json
from copy import deepcopy
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ECOSYSTEM_ID="GLOBAL-DATABASE-CORE-ECOSYSTEM"
API_CATALOG_REF="backend/api/global_ecosystem/global_api_ecosystem/global_database_api_ecosystem/official_api_registry.json"
def _registry(): return json.loads((ROOT/"provider_directory_registry.json").read_text(encoding="utf-8"))
PROVIDERS=tuple(_registry()["provider_records"])
CATEGORY_IDS=tuple(_registry()["categories"])
def list_providers(): return deepcopy(list(PROVIDERS))
def get_provider(provider_id: str):
    if not isinstance(provider_id,str) or not provider_id.strip(): return None
    key=provider_id.strip().casefold()
    return next((deepcopy(p) for p in PROVIDERS if p["provider_id"]==key),None)
def list_categories(): return list(CATEGORY_IDS)
def validate_catalog():
    r=_registry(); ids=[p["provider_id"] for p in PROVIDERS]
    missing=[p["provider_id"] for p in PROVIDERS if not (ROOT/f'{p["provider_id"]}_database_core_ecosystem'/"provider.json").is_file()]
    valid=len(ids)==len(set(ids)) and not missing and len(ids)==r["provider_count"]
    return {"valid":valid,"provider_count":len(ids),"category_count":len(CATEGORY_IDS),"missing_provider_packages":missing}
