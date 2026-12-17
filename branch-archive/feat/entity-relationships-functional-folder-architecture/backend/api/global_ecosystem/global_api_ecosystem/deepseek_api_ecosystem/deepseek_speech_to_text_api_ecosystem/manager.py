"""Speech to Text endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "speech_to_text", "name": "Speech to Text", "operations": [{"method": "POST", "path": "/v1/tools/asr"}], "official_reference": "https://api-docs.deepseek.com/api/asr/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
