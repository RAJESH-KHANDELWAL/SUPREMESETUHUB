"""Canonical read-only manager for Global Database CORE."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
ECOSYSTEM_ID="GLOBAL-DATABASE-CORE-ECOSYSTEM"
def _registry(): return json.loads((ROOT/"provider_directory_registry.json").read_text(encoding="utf-8"))
def list_providers(): return list(_registry()["provider_records"])
def get_provider(provider_id: str):
    key=provider_id.strip().casefold()
    return next((p for p in list_providers() if p["provider_id"]==key),None)
def list_categories(): return list(_registry()["categories"])
def validate_catalog():
    r=_registry(); ps=r["provider_records"]; ids=[p["provider_id"] for p in ps]
    return {"valid":len(ids)==len(set(ids)) and all((ROOT/f'{p["provider_id"]}_database_core_ecosystem'/"provider.json").is_file() for p in ps),"provider_count":len(ps),"category_count":len(r["categories"])}
