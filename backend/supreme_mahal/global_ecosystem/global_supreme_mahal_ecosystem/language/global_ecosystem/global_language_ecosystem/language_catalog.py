"""Illustrative locale catalog; does not perform translation."""
SUPPORTED_LOCALES = ("hi-IN", "en", "gu-IN", "mr-IN", "pa-IN", "bn-IN", "ta-IN", "te-IN", "fr", "es", "de", "ar", "ja", "ko")

def resolve_locale(requested: str, default: str = "hi-IN") -> str:
    if default not in SUPPORTED_LOCALES:
        raise ValueError("Unsupported default locale")
    normalized = requested.strip().replace("_", "-").casefold()
    return next((locale for locale in SUPPORTED_LOCALES if locale.casefold() == normalized), default)
