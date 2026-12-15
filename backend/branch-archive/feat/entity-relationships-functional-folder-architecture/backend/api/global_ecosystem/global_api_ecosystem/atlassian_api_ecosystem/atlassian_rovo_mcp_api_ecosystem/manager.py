"""Atlassian Rovo MCP Server official API-family metadata manager; no network calls."""
from __future__ import annotations
API_FAMILY={"provider":"atlassian","family_id":"rovo_mcp","family_name":"Atlassian Rovo MCP Server","layer":"API","official_documentation":"https://developer.atlassian.com/cloud/rovo-mcp/","documentation_status":"OFFICIAL_DOCUMENTATION_INDEXED","live_connection_verified":False}
class AtlassianRovoMcpAPIManager:
 def catalog(self): return dict(API_FAMILY)
 def status(self): return {"success":True,**self.catalog(),"api_calls_performed":0}
def get_manager(): return AtlassianRovoMcpAPIManager()
__all__=["AtlassianRovoMcpAPIManager","get_manager","API_FAMILY"]
