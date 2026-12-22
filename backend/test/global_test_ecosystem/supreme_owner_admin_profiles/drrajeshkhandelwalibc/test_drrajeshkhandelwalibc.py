import importlib.util
from pathlib import Path
BACKEND = Path(__file__).resolve().parents[4]
MODULE = BACKEND / "py/global_ecosystem/global_py_ecosystem/supreme_owner_admin_profiles/drrajeshkhandelwalibc/drrajeshkhandelwalibc.py"
EXPECTED = {"user_id": "USR-7AD11C3BDCCDB5F9", "username": "DRRAJESHKHANDELWALIBC", "role_id": "SUPREME_OWNER_ADMIN", "status": "PENDING_ACCOUNT_VERIFICATION"}
def test_reserved_profile_contract():
    spec = importlib.util.spec_from_file_location("profile_module", MODULE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.get_profile() == EXPECTED
