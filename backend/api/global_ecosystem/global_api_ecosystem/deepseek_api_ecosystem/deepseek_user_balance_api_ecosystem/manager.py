"""Get User Balance endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "user_balance", "name": "Get User Balance", "operations": [{"method": "GET", "path": "/user/balance"}], "official_reference": "https://api-docs.deepseek.com/api/get-user-balance/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
