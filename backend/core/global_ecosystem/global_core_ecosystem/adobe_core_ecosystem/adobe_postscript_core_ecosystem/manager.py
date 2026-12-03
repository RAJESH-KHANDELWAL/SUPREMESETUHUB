"""Generic Adobe product Core manager; product identity is derived from its package folder."""
from pathlib import Path
class AdobeProductCoreManager:
    vendor = "Adobe"
    source_url = "https://www.adobe.com/products/catalog.html"
    catalogue_snapshot_date = "2026-11-30"
    def __init__(self):
        self.package_name = Path(__file__).resolve().parent.name
        self.product_slug = self.package_name.removeprefix("adobe_").removesuffix("_core_ecosystem")
    def get_metadata(self):
        return {"vendor": self.vendor, "product_slug": self.product_slug, "source_url": self.source_url, "catalogue_snapshot_date": self.catalogue_snapshot_date, "api_status": "NOT_ASSESSED", "live_connection_verified": False}
def get_manager():
    return AdobeProductCoreManager()
