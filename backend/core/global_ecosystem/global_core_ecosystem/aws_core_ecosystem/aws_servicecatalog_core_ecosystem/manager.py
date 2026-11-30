"""Metadata-only Core registry entry for AWS Service Catalog endpoints and quotas."""
SERVICE_NAME = "AWS Service Catalog endpoints and quotas"
SERVICE_SLUG = "servicecatalog"

def get_metadata():
    return {"provider":"aws","name":SERVICE_NAME,"slug":SERVICE_SLUG,"inventory_class":"GENERAL_REFERENCE_ENTRY","api_available":None,"live_connection_verified":False,"network_requests_enabled":False}

class AwsCoreServiceManager:
    def status(self): return get_metadata()

def get_manager(): return AwsCoreServiceManager()
