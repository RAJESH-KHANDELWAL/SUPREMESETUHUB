"""Cohere API ecosystem metadata based on the official v2 API reference."""

PROVIDER_API_ECOSYSTEM = {
    "provider_id": "cohere",
    "name": "COHERE API ECOSYSTEM",
    "vendor": "Cohere",
    "families": ["AI", "DEVELOPER"],
    "api_version": "v2",
    "api_families": [
        "CHAT",
        "EMBED",
        "RERANK",
        "PARSE",
        "AUDIO_TRANSCRIPTIONS",
    ],
    "api_family_paths": [
        "/v2/chat",
        "/v2/embed",
        "/v2/rerank",
        "/v2/parse",
        "/v2/audio/transcriptions",
    ],
    "official_reference_urls": [
        "https://docs.cohere.com/v2/reference/chat",
        "https://docs.cohere.com/reference/embed",
        "https://docs.cohere.com/reference/rerank",
        "https://docs.cohere.com/v2/reference/parse",
        "https://docs.cohere.com/reference/create-audio-transcription",
    ],
    "legacy_internal_modules": [
        "CLASSIFY",
        "TOKENIZE",
    ],
    "scope": (
        "Official documented Cohere v2 inference endpoints. Existing Classify "
        "and Tokenize packages are retained as legacy/internal compatibility "
        "modules and are not counted as current v2 top-level endpoints."
    ),
    "status": "DOCUMENTED_CATALOG_ONLY",
    "live_connection_verified": False,
}


def list_cohere_api_ecosystems():
    """Return documented Cohere v2 API families."""
    return list(PROVIDER_API_ECOSYSTEM["api_families"])


def get_cohere_api_ecosystem():
    """Return a safe copy of Cohere provider API metadata."""
    return {
        **PROVIDER_API_ECOSYSTEM,
        "families": list(PROVIDER_API_ECOSYSTEM["families"]),
        "api_families": list(PROVIDER_API_ECOSYSTEM["api_families"]),
        "api_family_paths": list(PROVIDER_API_ECOSYSTEM["api_family_paths"]),
        "official_reference_urls": list(PROVIDER_API_ECOSYSTEM["official_reference_urls"]),
        "legacy_internal_modules": list(PROVIDER_API_ECOSYSTEM["legacy_internal_modules"]),
    }
