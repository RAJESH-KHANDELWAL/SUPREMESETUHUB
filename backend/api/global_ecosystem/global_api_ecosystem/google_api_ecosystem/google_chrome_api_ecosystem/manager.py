"""API assessment record for Chrome; no API is assumed from product existence."""
API = {"product_id": "chrome", "product_name": "Chrome", "source": "https://about.google/products/", "api_status": "NOT_ASSESSED", "official_api_documentation": None, "authentication": None, "scopes": [], "live_connection_verified": False}

def get_api_status():
    return dict(API)
