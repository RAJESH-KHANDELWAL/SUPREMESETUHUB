"""GitHub GitHub Copilot Cloud Sandboxes CORE metadata service; no provider network calls."""
from ..official_product_catalog import get_official_product
PRODUCT_SLUG = "sandbox"
class GitHubProductService:
    def metadata(self):
        item = get_official_product(PRODUCT_SLUG)
        return item or {"provider":"github","slug":PRODUCT_SLUG,"registered":False}
    def status(self):
        item = self.metadata()
        return {"provider":"github","product":PRODUCT_SLUG,"registered":item.get("slug")==PRODUCT_SLUG,"runtime_verified":False,"live_calls_enabled":False}
def get_service():
    return GitHubProductService()
