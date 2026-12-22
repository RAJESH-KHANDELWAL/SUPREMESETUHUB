"""Profile identity contract; does not activate or grant permissions."""
PROFILE = {
    "user_id": "USR-3859A1C466C19F8F",
    "username": "DRRAJESHKHANDELWALIBCOFFICIAL",
    "role_id": "SUPREME_OWNER_ADMIN",
    "status": "PENDING_ACCOUNT_VERIFICATION",
}


def get_profile():
    """Return the reserved profile designation."""
    return dict(PROFILE)
