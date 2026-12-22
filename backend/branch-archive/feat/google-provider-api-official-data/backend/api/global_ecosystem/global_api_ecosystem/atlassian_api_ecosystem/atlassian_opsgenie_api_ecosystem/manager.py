"""Opsgenie REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"opsgenie","family_name":"Opsgenie REST API","layer":"API","official_documentation":"https://docs.opsgenie.com/docs/api-overview","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False,"lifecycle_status":"END_OF_SUPPORT_SCHEDULED","end_of_support_date":"2027-04-05","migration_targets":["JIRA_SERVICE_MANAGEMENT","COMPASS"]}
class AtlassianOpsgenieAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianOpsgenieAPIManager()
__all__=["AtlassianOpsgenieAPIManager","get_manager","API_FAMILY"]
