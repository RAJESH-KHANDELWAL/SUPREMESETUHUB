"""Regression tests for the singular Team, Membership and Department services."""
from backend.database.service import DatabaseService
from backend.team.service import TeamService
from backend.membership.service import MembershipService
from backend.department.service import DepartmentService


def _database(tmp_path, name):
    return DatabaseService(str(tmp_path / name))


def test_team_crud(tmp_path):
    service = TeamService(_database(tmp_path, "team.sqlite3"))
    assert service.initialize()["status"] == "READY"
    team = service.create("Operations", "Operations", "ORG-1", team_leader_id="USER-1")
    assert service.get(team.team_id).team_name == "Operations"
    assert service.update(team.team_id, status="INACTIVE").status == "INACTIVE"
    assert service.search("Oper")[0].team_id == team.team_id
    assert service.delete(team.team_id) is True
    assert service.get(team.team_id) is None


def test_membership_lifecycle(tmp_path):
    service = MembershipService(_database(tmp_path, "membership.sqlite3"))
    assert service.initialize()["status"] == "READY"
    item = service.create("USER-1", "ORG-1", team_id="TEAM-1", role_id="ROLE-1")
    assert service.get(item.membership_id).member_id == "USER-1"
    assert len(service.list(member_id="USER-1", organization_id="ORG-1")) == 1
    assert service.update_status(item.membership_id, "SUSPENDED").status == "SUSPENDED"
    assert service.delete(item.membership_id) is True
    assert service.get(item.membership_id) is None


def test_department_crud(tmp_path):
    service = DepartmentService(_database(tmp_path, "department.sqlite3"))
    assert service.initialize()["status"] == "READY"
    item = service.create("ORG-1", "Finance", department_head_id="USER-2")
    assert service.get(item.department_id).department_name == "Finance"
    assert service.update(item.department_id, display_name="Finance & Accounts").display_name == "Finance & Accounts"
    assert service.search("Finance")[0].department_id == item.department_id
    assert service.delete(item.department_id) is True
    assert service.get(item.department_id) is None
