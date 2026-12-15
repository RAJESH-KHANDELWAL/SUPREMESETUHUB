"""Generic Adobe product API assessment manager; no API is assumed to exist."""
from pathlib import Path
class AdobeProductApiManager:
    vendor = "Adobe"
    developer_console_url = "https://developer.adobe.com/developer-console/docs/guides/apis-and-services"
    def __init__(self):
        self.package_name = Path(__file__).resolve().parent.name
        self.product_slug = self.package_name.removeprefix("adobe_").removesuffix("_api_ecosystem")
    def get_metadata(self):
        return {"vendor":self.vendor,"product_slug":self.product_slug,"developer_console_url":self.developer_console_url,"api_status":"NOT_ASSESSED","official_api_documentation":None,"authentication_configured":False,"live_connection_verified":False}
def get_manager():
    return AdobeProductApiManager()
