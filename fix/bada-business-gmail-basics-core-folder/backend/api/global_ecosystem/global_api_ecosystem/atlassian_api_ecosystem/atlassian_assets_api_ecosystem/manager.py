"""Assets / CMDB REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"assets","family_name":"Assets / CMDB REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/assets/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianAssetsAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianAssetsAPIManager()
__all__=["AtlassianAssetsAPIManager","get_manager","API_FAMILY"]
