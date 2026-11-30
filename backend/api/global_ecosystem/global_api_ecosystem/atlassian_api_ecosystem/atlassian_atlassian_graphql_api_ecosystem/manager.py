"""Atlassian Platform GraphQL API official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"atlassian_graphql","family_name":"Atlassian Platform GraphQL API","layer":"API","official_documentation":"https://developer.atlassian.com/platform/atlassian-graphql-api/graphql/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianAtlassianGraphqlAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianAtlassianGraphqlAPIManager()
__all__=["AtlassianAtlassianGraphqlAPIManager","get_manager","API_FAMILY"]
