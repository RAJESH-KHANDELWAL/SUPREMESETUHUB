"""Relationship lifecycle vocabulary; transitions require an application policy."""
LIFECYCLE_STATES = frozenset({"DRAFT", "PENDING_REVIEW", "ACTIVE", "SUSPENDED", "EXPIRED", "REJECTED"})
DEFAULT_VERIFICATION_STATUS = "UNVERIFIED"

def validate_lifecycle_state(value: str) -> str:
    normalized = str(value).strip().upper()
    if normalized not in LIFECYCLE_STATES:
        raise ValueError(f"Unsupported lifecycle state: {value}")
    return normalized
