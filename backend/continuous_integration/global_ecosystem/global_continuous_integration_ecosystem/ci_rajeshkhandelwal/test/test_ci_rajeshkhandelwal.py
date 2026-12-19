"""Contract test for RAJESHKHANDELWAL; designation only, not account activation."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"user_id": "USR-B7E009D3DA7E9D2A", "username": "RAJESHKHANDELWAL", "role_id": "SUPREME_OWNER_ADMIN", "status": "PENDING_ACCOUNT_VERIFICATION"}


def test_profile_manifest_matches_reserved_identity():
    actual = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    for key, value in EXPECTED.items():
        assert actual[key] == value


def test_profile_has_python_and_php_entrypoints():
    assert (ROOT / "ci_rajeshkhandelwal.py").is_file()
    assert (ROOT / "ci_rajeshkhandelwal.php").is_file()
