"""Atlassian Cloud Migration APIs metadata manager; exact per-product references pending."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"migration_api","family_name":"Atlassian Cloud Migration APIs","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/","documentation_status":"OFFICIAL_INDEX_LISTED_REFERENCE_PENDING","live_connection_verified":False}
class AtlassianMigrationAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianMigrationAPIManager()
__all__=["AtlassianMigrationAPIManager","get_manager","API_FAMILY"]
