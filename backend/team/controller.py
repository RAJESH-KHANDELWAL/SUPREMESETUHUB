"""Team controller; delegates persistence and validation to TeamService."""
from .service import TeamService

class TeamController:
    def __init__(self, service: TeamService | None = None):
        self.service = service or TeamService()
    def initialize(self): return self.service.initialize()
    def create(self, **values): return self.service.create(**values)
    def get(self, team_id): return self.service.get(team_id)
    def update(self, team_id, **values): return self.service.update(team_id, **values)
    def delete(self, team_id): return self.service.delete(team_id)
    def list(self, organization_id=None, status=None): return self.service.list(organization_id, status)
    def search(self, query): return self.service.search(query)
