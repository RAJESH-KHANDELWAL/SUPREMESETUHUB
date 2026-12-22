"""Integration tests for the singular backend.profile package."""
from backend.profile.controller import ProfileController


def test_profile_crud_and_multiple_profiles_share_one_user_id(tmp_path, monkeypatch):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "profiles-test.db"))
    controller = ProfileController()

    try:
        personal = controller.create(
            profile_id="PRF-TEST-001",
            master_id="USR-TEST-001",
            profile_type="PERSONAL",
            profile_name="Personal Profile",
        )
        student = controller.create(
            profile_id="PRF-TEST-002",
            master_id="USR-TEST-001",
            profile_type="STUDENT",
            profile_name="Student Profile",
        )

        assert personal.master_id == student.master_id == "USR-TEST-001"
        assert personal.profile_id != student.profile_id

        records = controller.list(master_id="USR-TEST-001")
        assert {item.profile_id for item in records} == {
            "PRF-TEST-001",
            "PRF-TEST-002",
        }

        updated = controller.update(
            "PRF-TEST-002",
            {"profile_name": "Updated Student Profile", "verified": True},
        )
        assert updated is not None
        assert updated.profile_name == "Updated Student Profile"
        assert updated.verified is True
        assert controller.exists("PRF-TEST-002") is True

        assert controller.delete("PRF-TEST-001") is True
        assert controller.get("PRF-TEST-001") is None
        assert controller.exists("PRF-TEST-001") is False
    finally:
        controller.service.database_service.close()
