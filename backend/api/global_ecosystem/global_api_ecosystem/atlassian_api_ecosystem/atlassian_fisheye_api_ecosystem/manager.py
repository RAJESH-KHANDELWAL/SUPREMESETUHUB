"""Fisheye REST API official Data Center API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"fisheye","family_name":"Fisheye REST API","layer":"API","platform":"DATA_CENTER","official_documentation":"https://docs.atlassian.com/fisheye-crucible/latest/wadl/fisheye.html","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","lifecycle_status":"DATA_CENTER_LIFECYCLE_REQUIRES_VERSION_CHECK","live_connection_verified":False}
class AtlassianFisheyeAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianFisheyeAPIManager()
__all__=["AtlassianFisheyeAPIManager","get_manager","API_FAMILY"]
