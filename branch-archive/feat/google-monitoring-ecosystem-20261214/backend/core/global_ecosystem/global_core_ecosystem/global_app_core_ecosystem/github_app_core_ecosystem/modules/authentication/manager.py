"""authentication metadata manager for GitHub APP CORE."""
import json
from pathlib import Path
PROVIDER_ID="github"
MODULE_ID="authentication"
def get_metadata(): return json.loads((Path(__file__).with_name("module.json")).read_text(encoding="utf-8"))
def validate():
 d=get_metadata(); return {"valid":d.get("provider_id")==PROVIDER_ID and d.get("module_id")==MODULE_ID}
