"""Canonical DeepSeek API ecosystem manager."""
from .deepseek_api_ecosystem import DEEPSEEK_API_ECOSYSTEM, list_deepseek_api_ecosystems
class DeepSeekApiManager:
 def get_catalog(self): return DEEPSEEK_API_ECOSYSTEM
 def list_families(self): return list_deepseek_api_ecosystems()
def get_manager(): return DeepSeekApiManager()
__all__=["DeepSeekApiManager","get_manager"]
