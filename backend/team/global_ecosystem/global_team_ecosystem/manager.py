"""Global team ecosystem manager facade."""
from backend.team.controller import TeamController
class GlobalTeamEcosystemManager(TeamController):
    """Canonical team controller facade."""
__all__ = ["GlobalTeamEcosystemManager"]
