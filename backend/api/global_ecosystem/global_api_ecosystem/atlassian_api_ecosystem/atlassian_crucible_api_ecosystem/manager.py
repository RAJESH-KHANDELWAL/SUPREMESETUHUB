"""Crucible REST API official Data Center API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"crucible","family_name":"Crucible REST API","layer":"API","platform":"DATA_CENTER","official_documentation":"https://docs.atlassian.com/fisheye-crucible/latest/wadl/crucible.html","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","lifecycle_status":"END_OF_SALE_END_OF_SUPPORT_SCHEDULED","end_of_sales_date":"2025-05-13","end_of_support_date":"2028-05-15","live_connection_verified":False}
class AtlassianCrucibleAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianCrucibleAPIManager()
__all__=["AtlassianCrucibleAPIManager","get_manager","API_FAMILY"]
