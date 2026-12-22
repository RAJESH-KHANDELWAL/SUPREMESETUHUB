"""CI contract for the four owner-controlled Supreme Owner Admin profiles."""
from __future__ import annotations

OWNER_PROFILES = (
    ("USR-D8F77F36D3194FA5", "RAJESHKHANDELWALOFFICIAL"),
    ("USR-B7E009D3DA7E9D2A", "RAJESHKHANDELWAL"),
    ("USR-3859A1C466C19F8F", "DRRAJESHKHANDELWALIBCOFFICIAL"),
    ("USR-7AD11C3BDCCDB5F9", "DRRAJESHKHANDELWALIBC"),
)

def profile_designations():
    return [
        {"user_id": user_id, "username": username,
         "role_id": "SUPREME_OWNER_ADMIN",
         "runtime_status": "PENDING_ACCOUNT_VERIFICATION"}
        for user_id, username in OWNER_PROFILES
    ]

def validate_profile_designations():
    profiles = profile_designations()
    assert len(profiles) == 4
    assert len({p["user_id"] for p in profiles}) == 4
    assert all(p["role_id"] == "SUPREME_OWNER_ADMIN" for p in profiles)
    return profiles
