"""Maa–Beti relationship core domain contract."""
RELATIONSHIP_TYPE = "maa_beti"
PARENT_ROLE = "maa"
CHILD_ROLE = "beti"

def relationship_contract():
    return {
        "relationship_type": RELATIONSHIP_TYPE,
        "parent_role": PARENT_ROLE,
        "child_role": CHILD_ROLE,
        "allowed_evidence_types": ["user_asserted", "document_verified", "authority_verified"],
        "default_verification_state": "unverified",
        "consent_required": True,
        "safeguarding_required": True,
    }
