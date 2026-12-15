"""Father–Son relationship API boundary."""
RELATIONSHIP_TYPE = "father_son"
PARENT_ROLE = "father"
CHILD_ROLE = "son"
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
