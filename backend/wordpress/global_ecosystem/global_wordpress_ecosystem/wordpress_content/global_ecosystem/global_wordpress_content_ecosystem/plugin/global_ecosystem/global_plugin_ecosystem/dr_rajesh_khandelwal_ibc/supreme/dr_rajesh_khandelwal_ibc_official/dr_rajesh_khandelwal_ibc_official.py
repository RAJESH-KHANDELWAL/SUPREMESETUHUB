"""Backend-side identity manifest for dr_rajesh_khandelwal_ibc_official."""
from copy import deepcopy
from pathlib import Path
from uuid import uuid4
import json

IDENTITY_NAME = "dr_rajesh_khandelwal_ibc_official"
PARENT_MODULE = "SUPREME"
PARENT_BRAND = "DR RAJESH KHANDELWAL IBC"

def identity_manifest() -> dict:
    return {
        "identity": IDENTITY_NAME,
        "parent_module": PARENT_MODULE,
        "parent_brand": PARENT_BRAND,
    }

PROFILE_DATA = json.loads(Path(__file__).with_name("profile_data.json").read_text(encoding="utf-8"))
PROFILE_KEY = IDENTITY_NAME
DISPLAY_NAME = PROFILE_DATA["display_name"]
USERNAME = PROFILE_DATA["username"]
PROFESSIONAL_TITLES = tuple(PROFILE_DATA["professional_titles"])
FIELD_LIMITS = {key: PROFILE_DATA["field_limits"][key + "_max_characters"] for key in ("bio", "description", "about")}

def get_profile() -> dict:
    """Return a defensive copy of this profile's independent data."""
    return deepcopy(PROFILE_DATA)


def generate_identity_ids() -> dict:
    """Generate IDs for first-time provisioning only.

    Persist the returned values in this profile's own database namespace.
    Callers must load existing values before generating replacements.
    """
    return {
        "usr_id": "USR-" + uuid4().hex.upper(),
        "profile_id": "PRF-" + uuid4().hex.upper(),
        "account_id": "ACC-" + uuid4().hex.upper(),
    }


def validate_profile() -> list[str]:
    """Return validation errors without modifying profile content."""
    errors = []
    if PROFILE_DATA["profile_key"] != PROFILE_KEY:
        errors.append("Profile key mismatch")
    if PROFILE_DATA["account_settings"]["display_name_is_username"] is False and PROFILE_DATA["display_name"] == PROFILE_DATA["username"]:
        errors.append("Display name and username must remain distinct")
    if len(PROFILE_DATA["bio"]) > FIELD_LIMITS["bio"]:
        errors.append("Bio exceeds 280 characters")
    if len(PROFILE_DATA["description"]) > FIELD_LIMITS["description"]:
        errors.append("Description exceeds 1000 characters")
    if len(PROFILE_DATA["about"]) > FIELD_LIMITS["about"]:
        errors.append("About exceeds 2000 characters")
    if "dr_rajesh_khandelwal_ibc" not in PROFILE_DATA["identity_separation"]["must_not_merge_with"]:
        errors.append("Independent-profile separation rule missing")
    return errors
