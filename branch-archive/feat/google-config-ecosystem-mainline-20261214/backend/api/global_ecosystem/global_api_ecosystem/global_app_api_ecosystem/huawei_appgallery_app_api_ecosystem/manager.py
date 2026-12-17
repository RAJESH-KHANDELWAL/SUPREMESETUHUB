"""Read-only Huawei AppGallery APP API discovery facade; not a live adapter."""
from pathlib import Path
PROVIDER_ID="huawei_appgallery"
PROVIDER_NAME="Huawei AppGallery"
MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def package_metadata(): return {"provider_id":PROVIDER_ID,"provider_name":PROVIDER_NAME,"layer":"API","status":"NOT_CONFIGURED","live_connection_verified":False,"modules":list(MODULES)}
def module_inventory():
 root=Path(__file__).resolve().parent/"modules"
 return [{"module_id":m,"path":str(root/m),"status":"NOT_CONFIGURED"} for m in MODULES]
def validate_package():
 root=Path(__file__).resolve().parent/"modules"
 missing=[m for m in MODULES if not (root/m/"module.json").is_file()]
 return {"valid":not missing,"missing_modules":missing}
