"""Official Cohere PARSE endpoint metadata."""
API_FAMILY="PARSE"
HTTP_METHOD="POST"
ENDPOINT="/v2/parse"
OFFICIAL_REFERENCE="https://docs.cohere.com/v2/reference/parse"
LIVE_CONNECTION_VERIFIED=False

def get_api_metadata():
    return {"provider_id":"cohere","api_family":API_FAMILY,"method":HTTP_METHOD,
            "path":ENDPOINT,"official_reference":OFFICIAL_REFERENCE,
            "live_connection_verified":LIVE_CONNECTION_VERIFIED}
