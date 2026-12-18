"""Official DigitalOcean API surface and endpoint-group inventory.

Counts and preview labels are copied from the official API reference. Metadata only;
this module performs no authentication or network requests.
"""
from __future__ import annotations
from copy import deepcopy
from typing import Any

SOURCE_URL = "https://docs.digitalocean.com/reference/api/reference/"
API_OVERVIEW_URL = "https://docs.digitalocean.com/reference/api/"
LAST_VERIFIED = "2026-12-01"

OFFICIAL_API_SURFACES: tuple[dict[str, Any], ...] = (
    {"id":"digitalocean-control-plane","name":"DigitalOcean API","kind":"REST","base_url":"https://api.digitalocean.com","scope":"Control-plane resources","source_url":SOURCE_URL},
    {"id":"spaces","name":"Spaces API","kind":"REST/XML","scope":"S3-compatible object storage","source_url":API_OVERVIEW_URL},
    {"id":"oauth","name":"OAuth API","kind":"OAuth","scope":"Third-party delegated authorization","source_url":API_OVERVIEW_URL},
    {"id":"metadata","name":"Metadata API","kind":"Link-local HTTP","base_url":"http://169.254.169.254","scope":"Droplet instance metadata","source_url":API_OVERVIEW_URL},
    {"id":"documentation-search","name":"Documentation Search API","kind":"HTTPS/JSON","scope":"Search documentation index; public preview and no authentication","source_url":API_OVERVIEW_URL},
)

# Public DigitalOcean API endpoint groups. Counts are endpoint counts as listed
# by the official generated API reference; preview is retained where stated.
PUBLIC_ENDPOINT_GROUPS: tuple[dict[str, Any], ...] = (
    {"name":"1-Click Applications","endpoints":2},
    {"name":"Account","endpoints":1},
    {"name":"Action Gateway","endpoints":60},
    {"name":"Action Gateway Data Plane","endpoints":6},
    {"name":"Actions","endpoints":2},
    {"name":"Add-Ons","endpoints":8},
    {"name":"Agent Platform API","endpoints":144},
    {"name":"Apps","endpoints":38},
    {"name":"Billing","endpoints":10},
    {"name":"Block Storage","endpoints":9},
    {"name":"Block Storage Actions","endpoints":4},
    {"name":"BYOIP Prefixes","endpoints":6},
    {"name":"CDN Endpoints","endpoints":6},
    {"name":"Certificates","endpoints":4},
    {"name":"Container Registries","endpoints":19},
    {"name":"Container Registry","endpoints":18},
    {"name":"Databases","endpoints":71},
    {"name":"Dedicated Inference","endpoints":13},
    {"name":"Domain Records","endpoints":6},
    {"name":"Domains","endpoints":4},
    {"name":"Droplet Actions","endpoints":4},
    {"name":"Droplet Autoscale Pools","endpoints":8},
    {"name":"Droplets","endpoints":19},
    {"name":"Firewalls","endpoints":11},
    {"name":"Floating IP Actions","endpoints":3},
    {"name":"Floating IPs","endpoints":4},
    {"name":"Functions","endpoints":13},
    {"name":"Harness Runtime","endpoints":67},
    {"name":"Harness Runtime Workspaces","endpoints":4,"status":"public_preview"},
    {"name":"Image Actions","endpoints":3},
    {"name":"Images","endpoints":9},
    {"name":"Insights","endpoints":46},
    {"name":"Kubernetes","endpoints":28},
    {"name":"Load Balancers","endpoints":10},
    {"name":"MicroVMs","endpoints":22},
    {"name":"Monitoring","endpoints":72,"status":"legacy_api_available"},
    {"name":"NFS","endpoints":11},
    {"name":"NFS Actions","endpoints":1},
    {"name":"Organizations","endpoints":2},
    {"name":"Partner Network Connect","endpoints":9},
    {"name":"Project Resources","endpoints":4},
    {"name":"Projects","endpoints":9},
    {"name":"Regions","endpoints":1},
    {"name":"Reserved IP Actions","endpoints":3},
    {"name":"Reserved IPs","endpoints":4},
    {"name":"Reserved IPv6","endpoints":4},
    {"name":"Reserved IPv6 Actions","endpoints":1},
    {"name":"Sandboxes","endpoints":33},
    {"name":"Security","endpoints":17},
    {"name":"Signals","endpoints":14},
    {"name":"Sizes","endpoints":1},
    {"name":"Snapshots","endpoints":4},
    {"name":"Spaces Keys","endpoints":6},
    {"name":"SSH Keys","endpoints":5},
    {"name":"Tags","endpoints":6},
    {"name":"Uptime","endpoints":11},
    {"name":"Vector Databases","endpoints":11},
    {"name":"VPC NAT Gateways","endpoints":5},
    {"name":"VPC Peerings","endpoints":5},
    {"name":"VPC Routes","endpoints":5,"status":"public_preview"},
    {"name":"VPC Subnets","endpoints":6,"status":"public_preview"},
)

INFERENCE_API_GROUPS: tuple[dict[str, Any], ...] = (
    {"name":"Agent Inference","endpoints":1},
    {"name":"Batch Inference","endpoints":7},
    {"name":"Embeddings","endpoints":1},
    {"name":"Serverless Inference","endpoints":12},
)

def get_api_catalog() -> dict[str, Any]:
    groups = deepcopy(list(PUBLIC_ENDPOINT_GROUPS))
    inference = deepcopy(list(INFERENCE_API_GROUPS))
    return {
        "provider":"digitalocean","source_url":SOURCE_URL,"overview_url":API_OVERVIEW_URL,
        "last_verified":LAST_VERIFIED,"api_surface_count":len(OFFICIAL_API_SURFACES),
        "api_surfaces":deepcopy(list(OFFICIAL_API_SURFACES)),
        "public_endpoint_group_count":len(groups),
        "public_endpoint_count":sum(g["endpoints"] for g in groups),
        "public_endpoint_groups":groups,
        "inference_group_count":len(inference),
        "inference_endpoint_count":sum(g["endpoints"] for g in inference),
        "inference_endpoint_groups":inference,
        "live_api_calls_enabled":False,
    }

def list_endpoint_groups() -> list[dict[str, Any]]:
    return deepcopy(list(PUBLIC_ENDPOINT_GROUPS) + list(INFERENCE_API_GROUPS))
