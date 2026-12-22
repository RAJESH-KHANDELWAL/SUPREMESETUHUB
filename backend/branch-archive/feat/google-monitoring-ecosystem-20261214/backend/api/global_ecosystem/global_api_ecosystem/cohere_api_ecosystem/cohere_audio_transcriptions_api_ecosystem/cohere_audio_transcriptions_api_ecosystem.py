"""Official Cohere AUDIO_TRANSCRIPTIONS endpoint metadata."""
API_FAMILY="AUDIO_TRANSCRIPTIONS"
HTTP_METHOD="POST"
ENDPOINT="/v2/audio/transcriptions"
OFFICIAL_REFERENCE="https://docs.cohere.com/reference/create-audio-transcription"
LIVE_CONNECTION_VERIFIED=False

def get_api_metadata():
    return {"provider_id":"cohere","api_family":API_FAMILY,"method":HTTP_METHOD,
            "path":ENDPOINT,"official_reference":OFFICIAL_REFERENCE,
            "live_connection_verified":LIVE_CONNECTION_VERIFIED}
