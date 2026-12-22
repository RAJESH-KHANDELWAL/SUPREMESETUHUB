"""CI profile contract for DRRAJESHKHANDELWALIBC."""
PROFILE = {
    "user_id": "USR-7AD11C3BDCCDB5F9",
    "username": "DRRAJESHKHANDELWALIBC",
    "role_id": "SUPREME_OWNER_ADMIN",
    "designation_status": "PENDING_ACCOUNT_VERIFICATION",
}

def validate_profile():
    assert PROFILE["role_id"] == "SUPREME_OWNER_ADMIN"
    assert PROFILE["user_id"].startswith("USR-")
    assert PROFILE["designation_status"] == "PENDING_ACCOUNT_VERIFICATION"
    return PROFILE
