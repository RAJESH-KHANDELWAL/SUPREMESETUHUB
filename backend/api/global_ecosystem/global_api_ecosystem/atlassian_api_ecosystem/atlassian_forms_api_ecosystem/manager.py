"""Forms REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"forms","family_name":"Forms REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/forms/rest/intro","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianFormsAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianFormsAPIManager()
__all__=["AtlassianFormsAPIManager","get_manager","API_FAMILY"]
