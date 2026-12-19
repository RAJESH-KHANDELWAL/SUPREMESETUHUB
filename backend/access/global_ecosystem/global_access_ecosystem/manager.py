"""Global RBAC authorization checks with default-deny semantics."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POLICY = ROOT / "access_policy.json"
ASSIGNMENTS = ROOT / "role_assignments.json"
ROLES = ROOT.parents[2] / "role" / "global_ecosystem" / "global_role_ecosystem" / "roles.json"

class AccessManager:
    def __init__(self, policy_path: Path = POLICY, assignments_path: Path = ASSIGNMENTS):
        self.policy_path = Path(policy_path)
        self.assignments_path = Path(assignments_path)

    def _json(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def role_for(self, user_id: str):
        data = self._json(self.assignments_path)
        for item in data.get("assignments", []):
            if item.get("user_id") == user_id and item.get("status") == "ACTIVE":
                return item.get("role_id")
        return None

    def has_permission(self, user_id: str, resource: str, action: str) -> bool:
        role_id = self.role_for(user_id)
        if not role_id:
            return False
        policy = self._json(self.policy_path)
        role_policy = policy.get("roles", {}).get(role_id)
        if role_policy is None:
            registry = self._json(ROLES)
            role = next((x for x in registry.get("custom_roles", []) if x.get("role_id") == role_id), None)
            if role is None:
                return False
            permissions = role.get("permissions", {})
            return action in permissions.get(resource, []) or "*" in permissions.get(resource, [])
        if role_policy.get("full_control") is True:
            return True
        resources = role_policy.get("resources", [])
        actions = role_policy.get("actions", [])
        return ("*" in resources or resource in resources) and ("*" in actions or action in actions)
