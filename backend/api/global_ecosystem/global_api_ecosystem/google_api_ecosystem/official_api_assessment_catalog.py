"""API assessment index for Google's official product directory."""
from .official_directory_catalog import get_catalog

def get_api_assessment():
    catalog = get_catalog()
    return {"source_url": catalog["source_url"], "products": [{"product_name": n, "api_status": "NOT_ASSESSED", "official_api_documentation": None, "live_connection_verified": False} for n in catalog["products"]], "count": catalog["count"]}
