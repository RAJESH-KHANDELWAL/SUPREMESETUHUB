"""Membership controller."""
from .service import MembershipService

class MembershipController:
    def __init__(self, service: MembershipService | None = None):
        self.service = service or MembershipService()
    def initialize(self): return self.service.initialize()
    def create(self, **values): return self.service.create(**values)
    def get(self, membership_id): return self.service.get(membership_id)
    def list(self, member_id=None, organization_id=None, status=None):
        return self.service.list(member_id, organization_id, status)
    def update_status(self, membership_id, status): return self.service.update_status(membership_id, status)
    def delete(self, membership_id): return self.service.delete(membership_id)
