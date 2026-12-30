"""Regression tests for the Backend Global Identity ecosystem."""
import re

import pytest

from backend.database.service import DatabaseService
from backend.identity.generator import IdentityGenerator
from backend.identity.global_ecosystem.global_identity_ecosystem.service import IdentityService
from backend.identity.global_ecosystem.global_user_identity_ecosystem.service import UserIdentityService


def test_user_management_exports_share_one_implementation():
    from backend.authentication import User, UserController, UserService
    from backend.authentication.global_ecosystem.global_authentication_ecosystem.user_management.global_ecosystem.global_user_management_ecosystem import (
        User as ManagedUser,
        UserController as ManagedController,
        UserService as ManagedService,
    )
    from backend.user.global_ecosystem.global_user_ecosystem import (
        User as GlobalUser,
        UserService as GlobalService,
    )

    assert User is ManagedUser is GlobalUser
    assert UserService is ManagedService is GlobalService
    assert UserController is ManagedController
    assert issubclass(UserIdentityService, ManagedService)


def test_global_identity_service_is_canonical_identity_service_facade():
    from backend.identity.service import IdentityService as CanonicalIdentityService
    assert IdentityService is CanonicalIdentityService


def test_global_user_identity_service_uses_one_permanent_usr_id(tmp_path):
    database = DatabaseService(db_path=str(tmp_path / "global_identity.db"))
    service = UserIdentityService(database_service=database)

    user = service.create_user(
        full_name="Global Identity Test",
        username="GLOBAL_IDENTITY_TEST",
        email="global-identity-test@example.com",
        password="test-password",
    )
    service.save_user(user)

    assert re.fullmatch(r"USR-[0-9A-F]{16}", user.user_id)
    assert service.get_user(user.user_id).user_id == user.user_id

    updated = service.update_user(user.user_id, full_name="Global Identity Updated")
    assert updated.user_id == user.user_id


def test_global_user_identity_does_not_create_an_alternate_user_id(tmp_path):
    database = DatabaseService(db_path=str(tmp_path / "global_identity_single_id.db"))
    service = UserIdentityService(database_service=database)
    user = service.create_user(
        full_name="Single User ID",
        username="SINGLE_USER_ID",
        email="single-user-id@example.com",
        password="test-password",
    )
    assert user.user_id.startswith("USR-")
    assert not hasattr(user, "global_user_id")
    assert not hasattr(user, "global_identity_user_id")


def test_global_user_identity_rejects_unverified_identifier_change(tmp_path):
    database = DatabaseService(db_path=str(tmp_path / "global_identity_verification.db"))
    service = UserIdentityService(database_service=database)
    user = service.create_user(
        full_name="Verification Required",
        username="VERIFY_REQUIRED",
        email="verify-required@example.com",
        password="test-password",
    )
    service.save_user(user)

    with pytest.raises(PermissionError):
        service.update_verified_identifiers(
            user.user_id,
            verification_receipt="unverified-receipt",
            email="new-address@example.com",
        )


def test_global_identity_user_id_generator_remains_unique():
    generated = {IdentityGenerator.generate_user_id() for _ in range(250)}
    assert len(generated) == 250
    assert all(re.fullmatch(r"USR-[0-9A-F]{16}", value) for value in generated)
