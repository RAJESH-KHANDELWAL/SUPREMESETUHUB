"""CI profile contract for RAJESHKHANDELWALOFFICIAL."""
PROFILE = {
    "user_id": "USR-D8F77F36D3194FA5",
    "username": "RAJESHKHANDELWALOFFICIAL",
    "role_id": "SUPREME_OWNER_ADMIN",
    "designation_status": "PENDING_ACCOUNT_VERIFICATION",
}

def validate_profile():
    assert PROFILE["role_id"] == "SUPREME_OWNER_ADMIN"
    assert PROFILE["user_id"].startswith("USR-")
    assert PROFILE["designation_status"] == "PENDING_ACCOUNT_VERIFICATION"
    return PROFILE
