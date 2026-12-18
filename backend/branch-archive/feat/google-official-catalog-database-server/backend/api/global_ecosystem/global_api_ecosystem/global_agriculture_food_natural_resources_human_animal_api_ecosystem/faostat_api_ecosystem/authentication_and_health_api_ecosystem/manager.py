"""Metadata manager for a first-class Agriculture API family package."""
from pathlib import Path

def get_package_metadata():
 package=Path(__file__).parent.name; provider=Path(__file__).parent.parent.name
 return {"layer":"GLOBAL_API","provider_slug":provider.removesuffix("_api_ecosystem"),"api_family_id":package.removesuffix("_api_ecosystem"),"package":package,"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","live_connection_verified":False,"requests_enabled":False}
class AgricultureApiFamilyManager:
 def metadata(self): return get_package_metadata()
 def status(self): return {"available":True,"catalogue_only":True,"live_connection_verified":False,"requests_enabled":False}
def get_manager(): return AgricultureApiFamilyManager()
