"""Chat Completions endpoint metadata; no HTTP transport."""
API_FAMILY={"provider": "deepseek", "family": "chat_completions", "name": "Chat Completions", "operations": [{"method": "POST", "path": "/chat/completions"}], "official_reference": "https://api-docs.deepseek.com/api/create-chat-completion/", "source_date": "2026-12-01", "live_call_enabled": False}
def get_catalog(): return dict(API_FAMILY)
