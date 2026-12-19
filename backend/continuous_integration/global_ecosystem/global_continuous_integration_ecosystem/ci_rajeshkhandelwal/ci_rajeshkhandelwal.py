"""CI profile contract for RAJESHKHANDELWAL."""
PROFILE = {
    "user_id": "USR-B7E009D3DA7E9D2A",
    "username": "RAJESHKHANDELWAL",
    "role_id": "SUPREME_OWNER_ADMIN",
    "designation_status": "PENDING_ACCOUNT_VERIFICATION",
}

def validate_profile():
    assert PROFILE["role_id"] == "SUPREME_OWNER_ADMIN"
    assert PROFILE["user_id"].startswith("USR-")
    assert PROFILE["designation_status"] == "PENDING_ACCOUNT_VERIFICATION"
    return PROFILE
