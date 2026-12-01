"""Statuspage REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"statuspage","family_name":"Statuspage REST API","layer":"API","official_documentation":"https://developer.statuspage.io/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianStatuspageAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianStatuspageAPIManager()
__all__=["AtlassianStatuspageAPIManager","get_manager","API_FAMILY"]
