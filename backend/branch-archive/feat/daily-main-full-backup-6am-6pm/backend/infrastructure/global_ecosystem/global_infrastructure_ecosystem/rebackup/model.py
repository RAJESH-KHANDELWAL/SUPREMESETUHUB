"""Metadata model for a planned secondary backup copy."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RebackupInfo:
    rebackup_id: str
    source_backup_id: str
    target_storage_id: str
    status: str
    created_at: str

    def to_dict(self) -> dict:
        return {
            "rebackup_id": self.rebackup_id,
            "source_backup_id": self.source_backup_id,
            "target_storage_id": self.target_storage_id,
            "status": self.status,
            "created_at": self.created_at,
            "execution_enabled": False,
        }
