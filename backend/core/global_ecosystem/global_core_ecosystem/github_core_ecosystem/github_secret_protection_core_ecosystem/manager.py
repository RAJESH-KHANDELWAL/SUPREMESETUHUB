"""Metadata manager for GitHub Secret Protection; no provider network calls."""
from ..official_product_catalog import get_official_product
PRODUCT_SLUG = "secret_protection"
class GitHubProductManager:
    def metadata(self):
        return get_official_product(PRODUCT_SLUG)
    def status(self):
        item = self.metadata()
        return {"provider":"github","product":PRODUCT_SLUG,"registered":item is not None,"runtime_verified":False,"live_calls_enabled":False}
def get_manager():
    return GitHubProductManager()
