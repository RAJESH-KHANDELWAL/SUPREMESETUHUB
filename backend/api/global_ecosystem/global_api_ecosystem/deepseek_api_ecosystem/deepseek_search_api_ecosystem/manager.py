"""Search endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "search", "name": "Search", "operations": [{"method": "POST", "path": "/v1/tools/search"}], "official_reference": "https://api-docs.deepseek.com/api/search/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
