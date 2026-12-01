"""Combined family/product metadata manager for GitHub apps."""
from ..catalog import list_github_families
from ..official_product_catalog import get_official_product
FAMILY = "apps"
PRODUCT_SLUG = "apps"
class GitHubAppsCoreManager:
    def metadata(self):
        family = next((x.copy() for x in list_github_families() if x.get("family") == FAMILY), None)
        product = get_official_product(PRODUCT_SLUG)
        return {"family":family,"product":product}
    def status(self):
        data=self.metadata()
        return {"provider":"github","family":FAMILY,"family_registered":data["family"] is not None,"product_registered":data["product"] is not None,"runtime_verified":False,"live_calls_enabled":False}
def get_manager():
    return GitHubAppsCoreManager()
