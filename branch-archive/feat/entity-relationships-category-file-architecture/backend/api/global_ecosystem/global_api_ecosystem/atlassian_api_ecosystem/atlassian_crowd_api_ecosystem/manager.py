"""Crowd Data Center REST API official Data Center API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"crowd","family_name":"Crowd Data Center REST API","layer":"API","platform":"DATA_CENTER","official_documentation":"https://developer.atlassian.com/server/crowd/rest/v700/intro/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","lifecycle_status":"DATA_CENTER_SALES_CLOSED_SUPPORT_END_SCHEDULED","new_customer_sales_end_date":"2026-03-30","end_of_support_date":"2029-03-28","live_connection_verified":False}
class AtlassianCrowdAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianCrowdAPIManager()
__all__=["AtlassianCrowdAPIManager","get_manager","API_FAMILY"]
