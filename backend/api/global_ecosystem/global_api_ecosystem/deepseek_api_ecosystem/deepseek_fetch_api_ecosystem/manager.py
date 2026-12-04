"""Fetch endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "fetch", "name": "Fetch", "operations": [{"method": "POST", "path": "/v1/tools/fetch"}], "official_reference": "https://api-docs.deepseek.com/api/fetch/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
