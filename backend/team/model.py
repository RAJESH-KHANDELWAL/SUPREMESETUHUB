"""Team domain model."""
from dataclasses import dataclass

@dataclass
class Team:
    team_id: str
    team_name: str
    display_name: str
    organization_id: str
    team_leader_id: str = ""
    description: str = ""
    status: str = "ACTIVE"

    def to_dict(self) -> dict:
        return {
            "team_id": self.team_id, "team_name": self.team_name,
            "display_name": self.display_name, "organization_id": self.organization_id,
            "team_leader_id": self.team_leader_id, "description": self.description,
            "status": self.status,
        }
