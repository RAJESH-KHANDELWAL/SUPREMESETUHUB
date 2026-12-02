"""authentication metadata manager for Huawei AppGallery APP API."""
import json
from pathlib import Path
PROVIDER_ID="huawei_appgallery"
MODULE_ID="authentication"
def get_metadata(): return json.loads((Path(__file__).with_name("module.json")).read_text(encoding="utf-8"))
def validate():
 d=get_metadata(); return {"valid":d.get("provider_id")==PROVIDER_ID and d.get("module_id")==MODULE_ID and d.get("live_connection_verified") is False}
