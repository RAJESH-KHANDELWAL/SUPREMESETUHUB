"""DeepSeek research model family catalogue; not API model IDs."""
PRODUCT={"provider": "deepseek", "product": "DeepSeek Research Models", "kind": "research_model_families", "description": "Research/release families V4.1, V4, V3.2, V3.1, R1 and V3; distinct from API model aliases.", "url": "https://www.deepseek.com/en/", "source": "https://www.deepseek.com/en/", "source_date": "2026-12-01", "live_provider_calls_enabled": False}
def get_catalog(): return dict(PRODUCT)
