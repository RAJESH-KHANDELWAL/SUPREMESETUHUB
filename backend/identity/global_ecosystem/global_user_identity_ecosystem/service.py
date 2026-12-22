"""Canonical user identity service facade.

USR IDs and user records remain owned by backend.authentication.user_management.UserService.
The contact-verification service is injected explicitly. Both services share
one DatabaseService instance so one-time receipt consumption and identity
updates are atomic.
"""
from backend.authentication.user_management.service import UserService


class UserIdentityService(UserService):
    """User identity service with permanent USR IDs and verified identifier changes."""

    def __init__(
        self,
        contact_verification_service=None,
        database_service=None,
    ):
        if contact_verification_service is not None:
            verification_database = contact_verification_service.database
            if database_service is not None and database_service is not verification_database:
                raise ValueError(
                    "Identity and contact verification must share the same DatabaseService instance."
                )
            database_service = verification_database
            verifier = contact_verification_service.verify_identity_change_receipt
        else:
            verifier = None

        super().__init__(
            identifier_verifier=verifier,
            database_service=database_service,
        )


__all__ = ["UserIdentityService"]
