import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_role_hierarchy_starts_with_supreme_owner_admin():
    path = ROOT / "role/global_ecosystem/global_role_ecosystem/roles.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    roles = data["system_roles"]
    assert [r["role_id"] for r in roles[:3]] == [
        "SUPREME_OWNER_ADMIN", "OWNER_ADMIN", "ADMIN"
    ]
    assert roles[0]["display_name"] == "👑 SUPREME OWNER ADMIN 👑"
    assert roles[0]["assignable"] is False
    assert data["custom_roles_policy"]["allow_emojis"] is True
    assert data["custom_roles_policy"]["allow_symbols"] is True
    assert data["custom_roles_policy"]["allow_digits"] is True


def test_supreme_owner_admin_has_global_full_control():
    path = ROOT / "access/global_ecosystem/global_access_ecosystem/access_policy.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    policy = data["roles"]["SUPREME_OWNER_ADMIN"]
    assert policy["full_control"] is True
    assert policy["resources"] == ["*"]
    assert policy["actions"] == ["*"]


def test_access_defaults_to_deny_until_active_assignment():
    from backend.access.global_ecosystem.global_access_ecosystem.manager import AccessManager
    manager = AccessManager()
    assert manager.role_for("USR-NOT-ASSIGNED") is None
    assert manager.has_permission("USR-NOT-ASSIGNED", "users", "read") is False


def test_role_assignments_do_not_activate_reserved_profiles():
    path = ROOT / "access/global_ecosystem/global_access_ecosystem/role_assignments.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["assignments"] == []
    assert all(p["status"] == "PENDING_ACCOUNT_VERIFICATION" for p in data["reserved_profiles"])
    assert all(p["proposed_role"] == "SUPREME_OWNER_ADMIN" for p in data["reserved_profiles"])
    assert len(data["reserved_profiles"]) == 4
