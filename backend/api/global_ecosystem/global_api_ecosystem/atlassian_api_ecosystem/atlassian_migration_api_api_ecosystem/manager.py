"""Atlassian Cloud Migration APIs official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"migration_api","family_name":"Atlassian Cloud Migration APIs","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/","documentation_status":"OFFICIAL_INDEX_LISTED_REFERENCE_PENDING","live_connection_verified":False}
class AtlassianMigrationApiAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianMigrationApiAPIManager()
__all__=["AtlassianMigrationApiAPIManager","get_manager","API_FAMILY"]
