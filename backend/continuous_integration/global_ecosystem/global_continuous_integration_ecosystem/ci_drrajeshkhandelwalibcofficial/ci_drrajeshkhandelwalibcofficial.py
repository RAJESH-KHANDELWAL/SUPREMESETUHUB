"""CI profile contract for DRRAJESHKHANDELWALIBCOFFICIAL."""
PROFILE = {
    "user_id": "USR-3859A1C466C19F8F",
    "username": "DRRAJESHKHANDELWALIBCOFFICIAL",
    "role_id": "SUPREME_OWNER_ADMIN",
    "designation_status": "PENDING_ACCOUNT_VERIFICATION",
}

def validate_profile():
    assert PROFILE["role_id"] == "SUPREME_OWNER_ADMIN"
    assert PROFILE["user_id"].startswith("USR-")
    assert PROFILE["designation_status"] == "PENDING_ACCOUNT_VERIFICATION"
    return PROFILE
