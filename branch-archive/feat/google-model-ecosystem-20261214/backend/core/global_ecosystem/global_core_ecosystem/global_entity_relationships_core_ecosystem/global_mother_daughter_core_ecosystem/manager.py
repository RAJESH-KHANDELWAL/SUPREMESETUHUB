"""Mother–Daughter relationship core domain contract."""
RELATIONSHIP_TYPE = "mother_dau"
PARENT_ROLE = "mother"
CHILD_ROLE = "daughter"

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
