"""Cohere Transcribe official product package; metadata only."""
PRODUCT = {"provider":"cohere","product":"Cohere Transcribe","kind":"speech_to_text","description":"Speech-to-text model family.","models":["cohere-transcribe-03-2026","cohere-transcribe-arabic-07-2026"],"api_families":["AUDIO_TRANSCRIPTIONS"],"source":"https://cohere.com/products","source_date":"2026-12-01","live_provider_calls_enabled":False}
def get_catalog():
    return {**PRODUCT, "models": list(PRODUCT["models"]), "api_families": list(PRODUCT["api_families"])}
