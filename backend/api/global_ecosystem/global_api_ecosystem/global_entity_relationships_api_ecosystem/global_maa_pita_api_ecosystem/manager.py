"""Request-shape validation for the Maa and Pita relationship ecosystem."""

DOMAIN = "maa_pita"
ALLOWED_RELATIONSHIP_TERMS = ["maa","pita","mother","father","parent"]


def validate_relationship(payload):
    if not isinstance(payload, dict):
        return {"valid": False, "errors": ["payload_must_be_object"]}
    subject = payload.get("subject_role")
    related = payload.get("related_role")
    if not isinstance(subject, str) or not isinstance(related, str):
        return {"valid": False, "errors": ["subject_role_and_related_role_required"]}
    allowed = set(ALLOWED_RELATIONSHIP_TERMS)
    if subject.strip().lower() not in allowed or related.strip().lower() not in allowed:
        return {"valid": False, "errors": ["role_outside_domain_vocabulary"]}
    return {"valid": True, "domain": DOMAIN, "relationship": [subject.strip().lower(), related.strip().lower()]}
