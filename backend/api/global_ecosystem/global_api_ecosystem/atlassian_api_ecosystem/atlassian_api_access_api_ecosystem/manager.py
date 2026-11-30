"""Atlassian API Access REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"api_access","family_name":"Atlassian API Access REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/admin/api-access/rest/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianApiAccessAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianApiAccessAPIManager()
__all__=["AtlassianApiAccessAPIManager","get_manager","API_FAMILY"]
