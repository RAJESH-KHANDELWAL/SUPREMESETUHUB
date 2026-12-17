"""Aya official product package; metadata only."""
PRODUCT = {"provider":"cohere","product":"Aya","kind":"multilingual_model_family","description":"Additional Cohere model family, separate from the seven top-level products.","models":["tiny-aya-global","tiny-aya-earth","tiny-aya-fire","tiny-aya-water","c4ai-aya-expanse-32b","c4ai-aya-vision-32b"],"api_families":["CHAT"],"source":"https://cohere.com/products","source_date":"2026-12-01","live_provider_calls_enabled":False}
def get_catalog():
    return {**PRODUCT, "models": list(PRODUCT["models"]), "api_families": list(PRODUCT["api_families"])}
