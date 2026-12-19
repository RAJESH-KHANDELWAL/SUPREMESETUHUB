"""Canonical user identity service facade.

USR IDs and user records remain owned by backend.users.UserService.
The contact-verification service is injected explicitly and must share the
same DatabaseService instance for atomic one-time receipt consumption.
"""
from backend.users.service import UserService


class UserIdentityService(UserService):
    """User identity service with permanent USR IDs and verified identifier changes."""

    def __init__(
        self,
        contact_verification_service=None,
        database_service=None,
    ):
        verifier = (
            contact_verification_service.verify_identity_change_receipt
            if contact_verification_service is not None
            else None
        )
        super().__init__(
            identifier_verifier=verifier,
            database_service=database_service,
        )


__all__ = ["UserIdentityService"]
