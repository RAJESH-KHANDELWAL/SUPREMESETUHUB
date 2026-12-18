"""Module discovery for Microsoft Azure India Regions Cloud API."""
from pathlib import Path
import json
MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def list_modules(): return MODULES
def get_module(module_id):
    key=str(module_id or "").strip().lower()
    if key not in MODULES:return None
    return json.loads((Path(__file__).resolve().parent/key/"module.json").read_text(encoding="utf-8"))
