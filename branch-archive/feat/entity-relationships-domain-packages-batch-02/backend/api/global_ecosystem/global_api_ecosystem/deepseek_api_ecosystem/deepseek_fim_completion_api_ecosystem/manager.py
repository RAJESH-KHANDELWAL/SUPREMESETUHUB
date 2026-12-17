"""FIM Completion (Beta) endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "fim_completion", "name": "FIM Completion (Beta)", "operations": [{"method": "POST", "path": "/completions"}], "official_reference": "https://api-docs.deepseek.com/api/create-completion/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
