"""API assessment index for Google Cloud official product-list entries."""
from backend.core.global_ecosystem.global_core_ecosystem.google_core_ecosystem.google_cloud_official_catalog import get_catalog

def get_api_assessment():
    c = get_catalog()
    return {"source_url": c["source_url"], "products": [{"product_name": n, "api_status": "NOT_ASSESSED", "official_api_documentation": None, "live_connection_verified": False} for n in c["products"]], "count": c["count"]}
