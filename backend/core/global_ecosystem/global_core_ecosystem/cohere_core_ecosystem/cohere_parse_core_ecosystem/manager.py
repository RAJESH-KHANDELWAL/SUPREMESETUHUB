"""Parse official product package; metadata only."""
PRODUCT = {"provider":"cohere","product":"Parse","kind":"document_vision_parser","description":"Document parsing and vision.","models":["parse-v5.0"],"api_families":["PARSE"],"source":"https://cohere.com/products","source_date":"2026-12-01","live_provider_calls_enabled":False}
def get_catalog():
    return {**PRODUCT, "models": list(PRODUCT["models"]), "api_families": list(PRODUCT["api_families"])}
