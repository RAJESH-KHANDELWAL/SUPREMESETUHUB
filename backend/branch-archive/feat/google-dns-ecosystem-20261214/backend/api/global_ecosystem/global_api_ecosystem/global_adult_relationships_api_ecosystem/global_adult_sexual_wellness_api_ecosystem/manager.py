"""Safe request classification for ADULT SEXUAL WELLNESS; scaffold only."""

CATEGORY = "ADULT SEXUAL WELLNESS"
MINIMUM_AGE = 18


def validate_request(*, age: int | None, consent_confirmed: bool, purpose: str) -> dict:
    """Validate declared eligibility and consent; does not verify identity or age."""
    if age is None or age < MINIMUM_AGE:
        return {"allowed": False, "reason": "adult_only"}
    if not consent_confirmed:
        return {"allowed": False, "reason": "consent_required"}
    if not purpose or not purpose.strip():
        return {"allowed": False, "reason": "purpose_required"}
    return {"allowed": True, "category": CATEGORY, "review_required": True}
