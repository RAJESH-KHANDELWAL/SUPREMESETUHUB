"""API metadata safeguards; no real-world age or consent verification."""
SENSITIVE_FIELDS = {
    "password", "token", "access_token", "refresh_token", "secret",
    "client_secret", "private_key", "government_id", "payment_card",
}
PROHIBITED_ADULT_CATEGORIES = (
    "minors", "child sexual abuse material", "non-consensual intimate imagery",
    "coercion", "trafficking", "exploitation",
)

def redact_metadata(value):
    if isinstance(value, dict):
        return {
            key: "[REDACTED]" if key.casefold() in SENSITIVE_FIELDS else redact_metadata(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact_metadata(item) for item in value]
    return value

def declared_adult_safety_boundary(*, adults_declared: bool, consent_declared: bool):
    return {
        "allowed_for_review": bool(adults_declared and consent_declared),
        "adult_only": True,
        "consent_required": True,
        "human_review_required": True,
        "age_or_consent_verified": False,
        "prohibited_categories": list(PROHIBITED_ADULT_CATEGORIES),
    }
