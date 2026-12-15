"""North official product package; metadata only."""
PRODUCT = {"provider":"cohere","product":"North","kind":"enterprise_ai_workspace","description":"Enterprise AI workspace; no separate public North endpoint asserted.","models":["north-small-translate-1.0","north-mini-code-1.0"],"api_families":["CHAT"],"source":"https://cohere.com/products","source_date":"2026-12-01","live_provider_calls_enabled":False}
def get_catalog():
    return {**PRODUCT, "models": list(PRODUCT["models"]), "api_families": list(PRODUCT["api_families"])}
