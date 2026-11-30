"""Atlassian Rovo A2A Gateway official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"rovo_a2a","family_name":"Atlassian Rovo A2A Gateway","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/rovo-a2a/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianRovoA2aAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianRovoA2aAPIManager()
__all__=["AtlassianRovoA2aAPIManager","get_manager","API_FAMILY"]
