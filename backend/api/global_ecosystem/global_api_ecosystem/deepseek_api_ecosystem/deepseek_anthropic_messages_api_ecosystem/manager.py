"""Anthropic Messages endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "anthropic_messages", "name": "Anthropic Messages", "operations": [{"method": "POST", "path": "/anthropic/v1/messages"}], "official_reference": "https://api-docs.deepseek.com/api/create-message/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
