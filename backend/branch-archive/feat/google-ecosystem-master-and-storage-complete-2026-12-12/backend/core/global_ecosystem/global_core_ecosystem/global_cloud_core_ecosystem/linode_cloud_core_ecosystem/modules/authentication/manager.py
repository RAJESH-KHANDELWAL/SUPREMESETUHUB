"""authentication metadata manager for Akamai Cloud (Linode) Cloud CORE."""
from pathlib import Path
import json
MODULE_ID="authentication"
def get_metadata(): return json.loads((Path(__file__).resolve().parent/"module.json").read_text(encoding="utf-8"))
def status(): return {"provider_id":"linode","module_id":MODULE_ID,"layer":"CORE","status":get_metadata()["status"],"live_connection_verified":False}
