"""Core policy rules for ADULT SEXUAL WELLNESS; scaffold only."""

CATEGORY = "ADULT SEXUAL WELLNESS"
MINIMUM_AGE = 18
PROHIBITED = (
    "minors_or_age_ambiguous_people",
    "coercion_or_exploitation",
    "non_consensual_intimate_imagery",
    "trafficking_or_blackmail",
)


def policy_decision(*, all_participants_adults: bool, freely_given_consent: bool,
                    privacy_respected: bool, prohibited_risk: bool = False) -> dict:
    checks = {
        "adult_only": all_participants_adults,
        "consent": freely_given_consent,
        "privacy": privacy_respected,
        "no_prohibited_risk": not prohibited_risk,
    }
    return {"allowed": all(checks.values()), "checks": checks,
            "requires_human_review": True}
