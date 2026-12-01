"""Text to Speech endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "text_to_speech", "name": "Text to Speech", "operations": [{"method": "POST", "path": "/v1/tools/tts"}], "official_reference": "https://api-docs.deepseek.com/api/tts/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
