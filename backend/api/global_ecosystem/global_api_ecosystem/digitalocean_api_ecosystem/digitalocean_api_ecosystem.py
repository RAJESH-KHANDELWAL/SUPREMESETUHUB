"""DigitalOcean provider-owned API ecosystem metadata.

The canonical inventory is maintained in official_api_assessment_catalog.py.
Catalog metadata only; no authentication or network requests are performed.
"""
from __future__ import annotations

DIGITALOCEAN_API_ECOSYSTEM = {
    "provider_id": "digitalocean",
    "name": "DIGITALOCEAN API ECOSYSTEM",
    "status": "CATALOG_ONLY",
    "live_connection_verified": False,
    "official_api_catalog": "official_api_assessment_catalog.py",
    "api_surface_count": 5,
    "public_endpoint_group_count": 61,
    "public_endpoint_count": 932,
    "inference_endpoint_group_count": 4,
    "inference_endpoint_count": 21,
    "api_overview_url": "https://docs.digitalocean.com/reference/api/",
    "api_reference_url": "https://docs.digitalocean.com/reference/api/reference/",
    "related_ecosystems": ["CLOUD", "HOSTING", "SERVER", "STORAGE", "VPS"],
    "provider_catalog_path": "backend/api/global_ecosystem/global_api_ecosystem/digitalocean_api_ecosystem",
    "credential_source": "environment_or_managed_secret_store",
}
