"""Focused regression tests for the backend Identity CI ecosystem."""
import re

from backend.identity.generator import IdentityGenerator
from backend.identity.validator import IdentityValidator


def test_user_id_is_single_canonical_usr_identifier():
    user_id = IdentityGenerator.generate_user_id()
    assert re.fullmatch(r"USR-[0-9A-F]{16}", user_id)


def test_profile_id_is_separate_from_user_id():
    user_id = IdentityGenerator.generate_user_id()
    profile_id = IdentityGenerator.generate_profile_id()
    assert re.fullmatch(r"USR-[0-9A-F]{16}", user_id)
    assert re.fullmatch(r"PRO-[0-9A-F]{16}", profile_id)
    assert user_id != profile_id


def test_user_id_generation_is_not_reused():
    generated = {IdentityGenerator.generate_user_id() for _ in range(100)}
    assert len(generated) == 100


def test_identity_validator_accepts_valid_contact_fields():
    assert IdentityValidator.validate_username("Rajesh_Official")
    assert IdentityValidator.validate_email("identity@example.com")
    assert IdentityValidator.validate_phone("9876543210")


def test_identity_validator_rejects_invalid_username_and_email():
    assert not IdentityValidator.validate_username("x")
    assert not IdentityValidator.validate_email("not-an-email")
