"""Models Core metadata; no transport."""
CAPABILITY={"provider": "deepseek", "capability": "Models", "endpoint": "GET /models", "status": "CONTRACT_ONLY", "source": "https://api-docs.deepseek.com/", "source_date": "2026-12-01", "live_provider_calls_enabled": False}
def get_catalog(): return dict(CAPABILITY)
