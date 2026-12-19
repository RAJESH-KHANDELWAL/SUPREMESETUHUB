"""Canonical user identity service facade.

USR IDs are generated and persisted by backend.users.UserService.
This module deliberately reuses that implementation rather than creating
a parallel identity store.
"""
from backend.users.service import UserService


class UserIdentityService(UserService):
    """User identity service with permanent USR IDs and verified identifier changes."""


__all__ = ["UserIdentityService"]
