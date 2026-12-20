"""Global project ecosystem manager facade."""
from backend.project.controller import ProjectController
class GlobalProjectEcosystemManager(ProjectController):
    """Canonical project controller facade."""
__all__ = ["GlobalProjectEcosystemManager"]
