"""CHAT Cohere API family metadata manager; no network calls."""
API_FAMILY = "CHAT"
ENDPOINT = "/v2/chat"
OFFICIAL_REFERENCE = "https://docs.cohere.com/v2/reference/chat"
STATUS = "DOCUMENTED_CATALOG_ONLY"
LIVE_CONNECTION_VERIFIED = False

def get_manager():
    return {"provider_id":"cohere","api_family":API_FAMILY,"endpoint":ENDPOINT,
            "official_reference":OFFICIAL_REFERENCE,"status":STATUS,
            "live_connection_verified":LIVE_CONNECTION_VERIFIED}

class CohereFamilyManager:
    def get_catalog(self):
        return get_manager()
