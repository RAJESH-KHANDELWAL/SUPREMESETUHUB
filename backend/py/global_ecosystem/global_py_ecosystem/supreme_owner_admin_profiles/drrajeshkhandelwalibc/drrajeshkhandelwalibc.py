"""Profile identity contract; does not activate or grant permissions."""
PROFILE = {
    "user_id": "USR-7AD11C3BDCCDB5F9",
    "username": "DRRAJESHKHANDELWALIBC",
    "role_id": "SUPREME_OWNER_ADMIN",
    "status": "PENDING_ACCOUNT_VERIFICATION",
}


def get_profile():
    """Return the reserved profile designation."""
    return dict(PROFILE)
