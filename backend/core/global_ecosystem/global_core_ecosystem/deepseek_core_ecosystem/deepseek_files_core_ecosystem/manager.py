"""Files API Core metadata; no transport."""
CAPABILITY={"provider": "deepseek", "capability": "Files API", "endpoint": "POST /files; GET /files; GET /files/{file_id}; DELETE /files/{file_id}", "status": "CONTRACT_ONLY", "source": "https://api-docs.deepseek.com/", "source_date": "2026-12-01", "live_provider_calls_enabled": False}
def get_catalog(): return dict(CAPABILITY)
