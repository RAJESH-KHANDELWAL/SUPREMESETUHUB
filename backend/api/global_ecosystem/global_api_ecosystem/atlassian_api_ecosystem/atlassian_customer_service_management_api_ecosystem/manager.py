"""Customer Service Management REST API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"customer_service_management","family_name":"Customer Service Management REST API","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/customer-service-management/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianCustomerServiceManagementAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianCustomerServiceManagementAPIManager()
__all__=["AtlassianCustomerServiceManagementAPIManager","get_manager","API_FAMILY"]
