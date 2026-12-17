"""Compass GraphQL API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"compass","family_name":"Compass GraphQL API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/compass/graphql/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianCompassAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianCompassAPIManager()
__all__=["AtlassianCompassAPIManager","get_manager","API_FAMILY"]
