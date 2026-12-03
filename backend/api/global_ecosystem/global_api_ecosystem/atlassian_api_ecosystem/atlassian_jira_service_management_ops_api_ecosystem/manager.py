"""Jira Service Management Operations REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"jira_service_management_ops","family_name":"Jira Service Management Operations REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/jira/service-desk-ops/rest/v2/intro/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianJiraServiceManagementOpsAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianJiraServiceManagementOpsAPIManager()
__all__=["AtlassianJiraServiceManagementOpsAPIManager","get_manager","API_FAMILY"]
