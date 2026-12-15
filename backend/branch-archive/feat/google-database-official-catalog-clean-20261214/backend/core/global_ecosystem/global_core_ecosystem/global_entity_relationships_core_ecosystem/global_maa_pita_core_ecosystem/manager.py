"""Canonical role vocabulary for the Maa and Pita relationship ecosystem."""

DOMAIN = "maa_pita"
ROLE_VOCABULARY = ["maa","pita","mother","father","parent"]


def normalize_role(value):
    if not isinstance(value, str):
        raise TypeError("role must be a string")
    normalized = value.strip().lower()
    if normalized not in ROLE_VOCABULARY:
        raise ValueError("role is outside this ecosystem vocabulary")
    return normalized


def describe_relationship(subject_role, related_role):
    return {"domain": DOMAIN, "subject_role": normalize_role(subject_role), "related_role": normalize_role(related_role)}
