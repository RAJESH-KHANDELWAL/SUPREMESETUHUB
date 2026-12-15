"""Mother–Daughter relationship API boundary."""
RELATIONSHIP_TYPE = "mother_dau"
PARENT_ROLE = "mother"
CHILD_ROLE = "daughter"
ECOSYSTEM_STATUS = "scaffold"

def describe_relationship():
    return {
        "relationship_type": RELATIONSHIP_TYPE,
        "parent_role": PARENT_ROLE,
        "child_role": CHILD_ROLE,
        "status": ECOSYSTEM_STATUS,
        "requires_consent_and_authorization": True,
        "legal_relationship_verified": False,
    }
