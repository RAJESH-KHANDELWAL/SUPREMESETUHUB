"""Organization and team membership model."""
from dataclasses import dataclass

@dataclass
class Membership:
    membership_id: str
    member_id: str
    organization_id: str
    team_id: str = ""
    role_id: str = ""
    membership_type: str = "STANDARD"
    status: str = "ACTIVE"
    joined_at: str | None = None
    expires_at: str | None = None

    def to_dict(self) -> dict:
        return {key: getattr(self, key) for key in self.__dataclass_fields__}
