"""Global Cloud API registry; read-only metadata, no provider calls."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def list_providers(): return json.loads((ROOT/"official_api_registry.json").read_text(encoding="utf-8"))["providers"]
def get_provider(provider_id):
    key=str(provider_id or "").strip().lower()
    return next((p for p in list_providers() if p["provider_id"]==key),None)
def status():
    rows=list_providers()
    return {"ecosystem_id":"GLOBAL-CLOUD-API-ECOSYSTEM","provider_count":len(rows),"integration_status":"NOT_CONFIGURED","live_connections":0,"network_calls_enabled":False}
