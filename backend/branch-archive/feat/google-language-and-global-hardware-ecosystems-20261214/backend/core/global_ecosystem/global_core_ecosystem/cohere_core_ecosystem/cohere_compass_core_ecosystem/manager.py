"""Compass official product package; metadata only."""
PRODUCT = {"provider":"cohere","product":"Compass","kind":"enterprise_search_bundle","description":"Search bundle composed of Embed, Rerank and Parse; not a standalone HTTP endpoint.","models":[],"api_families":["EMBED","RERANK","PARSE"],"source":"https://cohere.com/products","source_date":"2026-12-01","live_provider_calls_enabled":False}
def get_catalog():
    return {**PRODUCT, "models": list(PRODUCT["models"]), "api_families": list(PRODUCT["api_families"])}
