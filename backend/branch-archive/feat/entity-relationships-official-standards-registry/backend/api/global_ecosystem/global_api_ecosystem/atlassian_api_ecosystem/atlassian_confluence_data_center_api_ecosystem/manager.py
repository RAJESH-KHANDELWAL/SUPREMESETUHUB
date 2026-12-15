"""Confluence Data Center REST API official Data Center API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"confluence_data_center","family_name":"Confluence Data Center REST API","layer":"API","platform":"DATA_CENTER","official_documentation":"https://developer.atlassian.com/server/confluence/rest/v1100/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianConfluenceDataCenterAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianConfluenceDataCenterAPIManager()
__all__=["AtlassianConfluenceDataCenterAPIManager","get_manager","API_FAMILY"]
