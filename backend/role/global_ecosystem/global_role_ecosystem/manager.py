"""Global RBAC role registry and safe custom-role management."""
from __future__ import annotations
import json
import uuid
from pathlib import Path
ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "roles.json"
class RoleManager:
    def __init__(self, registry_path: Path = REGISTRY):
        self.registry_path = Path(registry_path)
    def _load(self):
        return json.loads(self.registry_path.read_text(encoding="utf-8"))
    def list_roles(self):
        data = self._load()
        return data["system_roles"] + data.get("custom_roles", [])
    @staticmethod
    def _require_role_management(actor_user_id: str):
        from backend.access.global_ecosystem.global_access_ecosystem.manager import AccessManager
        if not AccessManager().has_permission(actor_user_id, "roles", "manage"):
            raise PermissionError("Caller does not have roles.manage permission.")
    def create_custom_role(self, actor_user_id: str, display_name: str, permissions: dict):
        self._require_role_management(actor_user_id)
        if not isinstance(display_name, str) or not display_name.strip() or len(display_name) > 100:
            raise ValueError("Role display name must contain 1 to 100 Unicode characters.")
        if not isinstance(permissions, dict):
            raise ValueError("Permissions must be a resource-to-actions mapping.")
        from backend.access.global_ecosystem.global_access_ecosystem.manager import AccessManager
        access = AccessManager()
        for resource, actions in permissions.items():
            if not isinstance(resource, str) or not isinstance(actions, list):
                raise ValueError("Each permission must map a resource to a list of actions.")
            for action in actions:
                if not access.has_permission(actor_user_id, resource, action):
                    raise PermissionError("A custom role cannot grant permissions its creator does not hold.")
        data = self._load()
        role = {"role_id": "CUSTOM_" + uuid.uuid4().hex.upper(), "display_name": display_name.strip(), "level": 0, "system_role": False, "editable_name": True, "assignable": True, "scope": "assigned", "permissions": permissions}
        data.setdefault("custom_roles", []).append(role)
        self.registry_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
        return role
    def rename_custom_role(self, actor_user_id: str, role_id: str, display_name: str):
        self._require_role_management(actor_user_id)
        if not isinstance(display_name, str) or not display_name.strip() or len(display_name) > 100:
            raise ValueError("Role display name must contain 1 to 100 Unicode characters.")
        data = self._load()
        for role in data.get("custom_roles", []):
            if role["role_id"] == role_id:
                role["display_name"] = display_name.strip()
                self.registry_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
                return role
        raise ValueError("Custom role not found; system roles cannot be renamed.")
