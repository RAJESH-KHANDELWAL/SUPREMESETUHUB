"""Metadata-only Core registry entry for Amazon GameLift Streams."""
SERVICE_NAME = "Amazon GameLift Streams"
SERVICE_SLUG = "gameliftstreams"

def get_metadata():
    return {"provider":"aws","name":SERVICE_NAME,"slug":SERVICE_SLUG,"inventory_class":"GENERAL_REFERENCE_ENTRY","api_available":None,"live_connection_verified":False,"network_requests_enabled":False}

class AwsCoreServiceManager:
    def status(self): return get_metadata()

def get_manager(): return AwsCoreServiceManager()
