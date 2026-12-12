"""DigitalOcean API endpoint-group metadata manager; no network calls."""
from __future__ import annotations
from ..official_api_assessment_catalog import list_endpoint_groups
API_GROUP_ID = "harness_runtime_workspaces"
def _slug(value):
    import re, unicodedata
    value=unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+","_",value).strip("_")
class DigitalOceanEndpointGroupAPIManager:
    def get_api_group(self):
        return next((dict(item) for item in list_endpoint_groups() if _slug(item["name"]) == API_GROUP_ID),None)
    def status(self):
        group=self.get_api_group()
        return {"success":group is not None,"provider":"digitalocean","ecosystem_type":"api","catalog_only":True,"live_connection_verified":False,"api_calls_performed":0,"api_group":group}
    def health(self): return {"healthy":True,"mode":"metadata_only","network_requests_enabled":False}
def get_manager(): return DigitalOceanEndpointGroupAPIManager()
__all__=["DigitalOceanEndpointGroupAPIManager","get_manager","API_GROUP_ID"]
