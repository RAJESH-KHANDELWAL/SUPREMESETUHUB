import json
import re
from pathlib import Path

from backend.identity.generator import IdentityGenerator


def test_user_id_generator_uses_permanent_format():
    user_id = IdentityGenerator.generate_user_id()
    assert re.fullmatch(r"USR-[0-9A-F]{16}", user_id)


def test_four_owner_profiles_have_unique_reserved_user_ids():
    registry_path = (
        Path(__file__).resolve().parents[2]
        / "user/global_ecosystem/global_user_ecosystem/profiles.json"
    )
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    profiles = registry["profiles"]

    assert len(profiles) == 4
    usernames = [profile["username"] for profile in profiles]
    user_ids = [profile["user_id"] for profile in profiles]
    assert len(set(usernames)) == 4
    assert len(set(user_ids)) == 4
    assert all(re.fullmatch(r"USR-[0-9A-F]{16}", value) for value in user_ids)
    assert all(profile["status"] == "RESERVED" for profile in profiles)
