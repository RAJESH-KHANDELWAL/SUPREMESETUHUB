"""Microsoft Azure India Regions Cloud CORE package manager; metadata-only."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
PACKAGE_DIR=Path(__file__).resolve().parent
MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def get_provider()->dict[str,Any]: return json.loads((PACKAGE_DIR/"provider.json").read_text(encoding="utf-8"))
def list_modules()->tuple[str,...]: return MODULES
def get_module_metadata(module_id:str):
    key=str(module_id or "").strip().lower()
    if key not in MODULES: return None
    return json.loads((PACKAGE_DIR/"modules"/key/"module.json").read_text(encoding="utf-8"))
def status()->dict[str,Any]:
    p=get_provider()
    return {"provider_id":p["id"],"layer":"CORE","status":p["core_status"],"live_connection_verified":False,"module_count":len(MODULES)}
