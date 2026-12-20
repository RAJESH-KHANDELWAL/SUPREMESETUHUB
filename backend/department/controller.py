"""Department controller."""
from .service import DepartmentService

class DepartmentController:
    def __init__(self, service: DepartmentService | None = None):
        self.service = service or DepartmentService()
    def initialize(self): return self.service.initialize()
    def create(self, **values): return self.service.create(**values)
    def get(self, department_id): return self.service.get(department_id)
    def update(self, department_id, **values): return self.service.update(department_id, **values)
    def delete(self, department_id): return self.service.delete(department_id)
    def list(self, organization_id=None, status=None): return self.service.list(organization_id, status)
    def search(self, query): return self.service.search(query)
