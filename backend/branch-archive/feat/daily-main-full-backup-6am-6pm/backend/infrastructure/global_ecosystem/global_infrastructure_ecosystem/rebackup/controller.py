"""Controller for metadata-only rebackup planning."""

from .service import RebackupService


class RebackupController:
    def __init__(self, service: RebackupService | None = None):
        self.service = service or RebackupService()

    def create_plan(self, source_backup_id: str, target_storage_id: str) -> dict:
        return self.service.create_plan(source_backup_id, target_storage_id).to_dict()

    def get(self, rebackup_id: str) -> dict | None:
        record = self.service.get(rebackup_id)
        return record.to_dict() if record is not None else None

    def list(self) -> list[dict]:
        return [record.to_dict() for record in self.service.list_all()]
