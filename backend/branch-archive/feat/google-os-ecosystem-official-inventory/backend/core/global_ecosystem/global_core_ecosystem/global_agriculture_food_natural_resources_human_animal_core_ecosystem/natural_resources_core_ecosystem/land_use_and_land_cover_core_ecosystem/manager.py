"""Metadata manager for a first-class Agriculture CORE subdomain package."""
from pathlib import Path

def get_package_metadata():
    package=Path(__file__).parent.name; domain=Path(__file__).parent.parent.name
    return {"layer":"GLOBAL_CORE","domain_id":domain.removesuffix("_core_ecosystem"),"subdomain_id":package.removesuffix("_core_ecosystem"),"package":package,"status":"REGISTERED_METADATA","runtime_verified":False}
class AgricultureSubdomainCoreManager:
    def metadata(self): return get_package_metadata()
    def status(self): return {"available":True,"metadata_only":True,"runtime_verified":False}
def get_manager(): return AgricultureSubdomainCoreManager()
