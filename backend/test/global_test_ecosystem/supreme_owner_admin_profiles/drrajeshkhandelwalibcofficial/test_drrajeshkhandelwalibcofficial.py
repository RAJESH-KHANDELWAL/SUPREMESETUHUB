import importlib.util
from pathlib import Path

MODULE = Path(__file__).resolve().parents[4] / "py/global_ecosystem/global_py_ecosystem/supreme_owner_admin_profiles/drrajeshkhandelwalibcofficial/drrajeshkhandelwalibcofficial.py"
EXPECTED = {"user_id": "USR-3859A1C466C19F8F", "username": "DRRAJESHKHANDELWALIBCOFFICIAL", "role_id": "SUPREME_OWNER_ADMIN", "status": "PENDING_ACCOUNT_VERIFICATION"}


def test_reserved_profile_identity_and_role():
    spec = importlib.util.spec_from_file_location("profile_module", MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.get_profile() == EXPECTED
