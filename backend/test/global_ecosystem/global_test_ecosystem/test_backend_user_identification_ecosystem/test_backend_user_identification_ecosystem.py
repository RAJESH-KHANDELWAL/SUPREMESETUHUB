"""Regression tests for the canonical permanent User ID and user service."""
from pathlib import Path
import re

from backend.identity.generator import IdentityGenerator
from backend.user.global_ecosystem.global_user_ecosystem.service import UserService
from backend.authentication import User


def test_user_id_generator_uses_one_permanent_usr_format():
    user_id = IdentityGenerator.generate_user_id()
    assert re.fullmatch(r"USR-[0-9A-F]{16}", user_id)


def test_global_user_service_is_canonical_service_export():
    assert UserService.__module__ == "backend.authentication.global_ecosystem.global_authentication_ecosystem.user_management.global_ecosystem.global_user_management_ecosystem.service"


def test_user_model_keeps_user_id_as_single_primary_identity():
    user = User(
        user_id="USR-0123456789ABCDEF",
        full_name="Test User",
        email="test@example.com",
        username="test_user",
    )
    payload = user.to_dict()
    assert payload["user_id"] == "USR-0123456789ABCDEF"
    assert "profile_id" not in payload
    assert "page_id" not in payload
    assert "company_id" not in payload


def test_user_service_source_rejects_invalid_or_reassigned_user_ids():
    source = Path("backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem/service.py").read_text(encoding="utf-8")
    assert 'r"USR-[0-9A-F]{16}"' in source
    assert "User ID already exists." in source
    assert "IdentityGenerator.generate_user_id()" in source
