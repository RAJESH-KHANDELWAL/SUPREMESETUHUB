"""Jira Software Cloud REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"jira_software","family_name":"Jira Software Cloud REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/jira/software/rest/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianJiraSoftwareAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianJiraSoftwareAPIManager()
__all__=["AtlassianJiraSoftwareAPIManager","get_manager","API_FAMILY"]
