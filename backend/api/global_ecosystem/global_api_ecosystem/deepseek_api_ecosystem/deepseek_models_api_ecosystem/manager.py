"""List Models endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "models", "name": "List Models", "operations": [{"method": "GET", "path": "/models"}], "official_reference": "https://api-docs.deepseek.com/api/list-models/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
