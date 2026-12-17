"""Canonical role vocabulary for the Mother and Father relationship ecosystem."""

DOMAIN = "mother_father"
ROLE_VOCABULARY = ["mother","father","parent","guardian"]


def normalize_role(value):
    if not isinstance(value, str):
        raise TypeError("role must be a string")
    normalized = value.strip().lower()
    if normalized not in ROLE_VOCABULARY:
        raise ValueError("role is outside this ecosystem vocabulary")
    return normalized


def describe_relationship(subject_role, related_role):
    return {"domain": DOMAIN, "subject_role": normalize_role(subject_role), "related_role": normalize_role(related_role)}
