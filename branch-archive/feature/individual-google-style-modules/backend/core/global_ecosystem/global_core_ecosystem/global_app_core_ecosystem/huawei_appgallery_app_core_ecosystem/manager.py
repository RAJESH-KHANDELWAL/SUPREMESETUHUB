"""Read-only Huawei AppGallery APP CORE package manager."""
from pathlib import Path
PROVIDER_ID="huawei_appgallery"
PROVIDER_NAME="Huawei AppGallery"
MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def package_metadata(): return {"provider_id":PROVIDER_ID,"provider_name":PROVIDER_NAME,"layer":"CORE","status":"CATALOG_ONLY","live_connection_verified":False,"modules":list(MODULES)}
def module_inventory():
 root=Path(__file__).resolve().parent/"modules"
 return [{"module_id":m,"path":str(root/m),"status":"CATALOG_DEFINED"} for m in MODULES]
def validate_package():
 root=Path(__file__).resolve().parent/"modules"
 missing=[m for m in MODULES if not (root/m/"module.json").is_file()]
 return {"valid":not missing,"missing_modules":missing}
