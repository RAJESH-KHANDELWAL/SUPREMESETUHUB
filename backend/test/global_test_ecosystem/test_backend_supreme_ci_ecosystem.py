import json
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
EXPECTED = {
    ("USR-D8F77F36D3194FA5", "RAJESHKHANDELWALOFFICIAL"),
    ("USR-B7E009D3DA7E9D2A", "RAJESHKHANDELWAL"),
    ("USR-3859A1C466C19F8F", "DRRAJESHKHANDELWALIBCOFFICIAL"),
    ("USR-7AD11C3BDCCDB5F9", "DRRAJESHKHANDELWALIBC"),
}


def test_all_four_owner_profiles_are_designated_supreme_owner_admin():
    role_file = BACKEND / "role/global_ecosystem/global_role_ecosystem/roles.json"
    data = json.loads(role_file.read_text(encoding="utf-8"))
    assert data["system_roles"][0]["role_id"] == "SUPREME_OWNER_ADMIN"
    designated = {
        (p["user_id"], p["username"])
        for p in data["initial_assignments"]["supreme_owner_admin_profiles"]
    }
    assert designated == EXPECTED
    assert all(
        p["role_id"] == "SUPREME_OWNER_ADMIN"
        and p["status"] == "PENDING_ACCOUNT_VERIFICATION"
        for p in data["initial_assignments"]["supreme_owner_admin_profiles"]
    )


def test_access_ecosystem_lists_same_four_profiles_without_activating_accounts():
    access_file = BACKEND / "access/global_ecosystem/global_access_ecosystem/role_assignments.json"
    data = json.loads(access_file.read_text(encoding="utf-8"))
    listed = {
        (p["user_id"], p["username"])
        for p in data["reserved_profiles"]
    }
    assert listed == EXPECTED
    assert all(p["proposed_role"] == "SUPREME_OWNER_ADMIN" for p in data["reserved_profiles"])
    assert all(p["status"] == "PENDING_ACCOUNT_VERIFICATION" for p in data["reserved_profiles"])
    assert data["assignments"] == []


def test_supreme_owner_policy_is_global_full_control_but_default_deny_remains():
    policy_file = BACKEND / "access/global_ecosystem/global_access_ecosystem/access_policy.json"
    policy = json.loads(policy_file.read_text(encoding="utf-8"))
    root = policy["roles"]["SUPREME_OWNER_ADMIN"]
    assert root["full_control"] is True
    assert root["resources"] == ["*"]
    assert root["actions"] == ["*"]
    assert policy["default_deny"] is True


def test_both_ci_layers_contain_identical_four_profile_manifest():
    base = BACKEND / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    manifests = []
    for folder in ("ci_backend_supreme", "ci_backend_supreme_ecosystem"):
        manifest = json.loads((base / folder / "supreme_owner_profiles.json").read_text(encoding="utf-8"))
        assert manifest["role_id"] == "SUPREME_OWNER_ADMIN"
        assert manifest["designation_status"] == "PENDING_ACCOUNT_VERIFICATION"
        assert len(manifest["profiles"]) == 4
        manifests.append(manifest)
    assert manifests[0] == manifests[1]
    assert {(p["user_id"], p["username"]) for p in manifests[0]["profiles"]} == EXPECTED


def test_each_owner_has_a_dedicated_ci_folder_with_python_php_and_manifest():
    base = BACKEND / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    expected_profiles = {
        "ci_rajeshkhandelwalofficial": ("USR-D8F77F36D3194FA5", "RAJESHKHANDELWALOFFICIAL"),
        "ci_rajeshkhandelwal": ("USR-B7E009D3DA7E9D2A", "RAJESHKHANDELWAL"),
        "ci_drrajeshkhandelwalibcofficial": ("USR-3859A1C466C19F8F", "DRRAJESHKHANDELWALIBCOFFICIAL"),
        "ci_drrajeshkhandelwalibc": ("USR-7AD11C3BDCCDB5F9", "DRRAJESHKHANDELWALIBC"),
    }
    for folder, (user_id, username) in expected_profiles.items():
        directory = base / folder
        manifest = json.loads((directory / "profile.json").read_text(encoding="utf-8"))
        assert manifest["user_id"] == user_id
        assert manifest["username"] == username
        assert manifest["role_id"] == "SUPREME_OWNER_ADMIN"
        assert (directory / f"{folder}.py").is_file()
        assert (directory / f"{folder}.php").is_file()
        assert (directory / "README.md").is_file()


def test_each_profile_uses_separate_backend_workflow_test_py_and_php_layers():
    profiles = {
        "rajeshkhandelwalofficial": "USR-D8F77F36D3194FA5",
        "rajeshkhandelwal": "USR-B7E009D3DA7E9D2A",
        "drrajeshkhandelwalibcofficial": "USR-3859A1C466C19F8F",
        "drrajeshkhandelwalibc": "USR-7AD11C3BDCCDB5F9",
    }
    workflow = BACKEND / "workflow/global_ecosystem/global_workflow_ecosystem/workflow_supreme_owner_admin_profiles"
    py = BACKEND / "py/global_ecosystem/global_py_ecosystem/supreme_owner_admin_profiles"
    php = BACKEND / "php/global_ecosystem/global_php_ecosystem/supreme_owner_admin_profiles"
    tests = BACKEND / "test/global_test_ecosystem/supreme_owner_admin_profiles"
    ci = BACKEND / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    for profile, user_id in profiles.items():
        assert (workflow / profile / f"workflow_{profile}.yml").is_file()
        module = py / profile / f"{profile}.py"
        assert module.is_file()
        assert (py / profile / "profile.json").is_file()
        assert (php / profile / f"{profile}.php").is_file()
        assert (tests / profile / f"test_{profile}.py").is_file()
        assert (tests / profile / f"test_{profile}.php").is_file()
        manifest = json.loads((py / profile / "profile.json").read_text(encoding="utf-8"))
        assert manifest["user_id"] == user_id
        assert manifest["role_id"] == "SUPREME_OWNER_ADMIN"
        assert manifest["status"] == "PENDING_ACCOUNT_VERIFICATION"
        ci_folder = ci / f"ci_{profile}"
        assert not (ci_folder / "workflow").exists()
        assert not (ci_folder / "test").exists()
