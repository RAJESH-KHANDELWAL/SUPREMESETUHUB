"""Profile identity contract; does not activate or grant permissions."""
PROFILE = {
    "user_id": "USR-B7E009D3DA7E9D2A",
    "username": "RAJESHKHANDELWAL",
    "role_id": "SUPREME_OWNER_ADMIN",
    "status": "PENDING_ACCOUNT_VERIFICATION",
}


def get_profile():
    """Return the reserved profile designation."""
    return dict(PROFILE)
