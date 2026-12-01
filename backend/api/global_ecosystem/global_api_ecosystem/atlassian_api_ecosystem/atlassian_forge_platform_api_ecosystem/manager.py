"""Forge Platform APIs and Runtime official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"forge_platform","family_name":"Forge Platform APIs and Runtime","layer":"API","official_documentation":"https://developer.atlassian.com/platform/forge/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianForgePlatformAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianForgePlatformAPIManager()
__all__=["AtlassianForgePlatformAPIManager","get_manager","API_FAMILY"]
