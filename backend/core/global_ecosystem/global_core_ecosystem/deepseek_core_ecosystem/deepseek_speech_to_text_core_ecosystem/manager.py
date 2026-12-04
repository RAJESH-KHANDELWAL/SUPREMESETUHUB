"""Speech to Text Core metadata; no transport."""
CAPABILITY={"provider": "deepseek", "capability": "Speech to Text", "endpoint": "POST /v1/tools/asr", "status": "CONTRACT_ONLY", "source": "https://api-docs.deepseek.com/", "source_date": "2026-12-01", "live_provider_calls_enabled": False}
def get_catalog(): return dict(CAPABILITY)
