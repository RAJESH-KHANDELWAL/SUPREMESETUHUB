"""Responses endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "responses", "name": "Responses", "operations": [{"method": "POST", "path": "/responses"}], "official_reference": "https://api-docs.deepseek.com/api/create-response/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
