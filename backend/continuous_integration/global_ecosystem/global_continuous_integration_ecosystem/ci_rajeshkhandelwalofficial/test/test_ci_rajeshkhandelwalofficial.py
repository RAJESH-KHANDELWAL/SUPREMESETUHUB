"""Contract test for RAJESHKHANDELWALOFFICIAL; designation only, not account activation."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"user_id": "USR-D8F77F36D3194FA5", "username": "RAJESHKHANDELWALOFFICIAL", "role_id": "SUPREME_OWNER_ADMIN", "status": "PENDING_ACCOUNT_VERIFICATION"}


def test_profile_manifest_matches_reserved_identity():
    actual = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    for key, value in EXPECTED.items():
        assert actual[key] == value


def test_profile_has_python_and_php_entrypoints():
    assert (ROOT / "ci_rajeshkhandelwalofficial.py").is_file()
    assert (ROOT / "ci_rajeshkhandelwalofficial.php").is_file()
