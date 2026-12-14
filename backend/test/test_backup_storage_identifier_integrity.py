from __future__ import annotations

from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.backup import BackupService
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.storage import StorageService


def test_backup_ids_do_not_collide_after_deleting_last_record(monkeypatch, tmp_path):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "backup-identifiers.db"))
    service = BackupService()
    try:
        first = service.create(name="first", backup_type="full")
        assert service.delete(first.backup_id) is True

        second = service.create(name="second", backup_type="full")

        assert second.backup_id != first.backup_id
        assert service.get(second.backup_id) is not None
    finally:
        service.database.service.close()


def test_storage_ids_do_not_collide_after_deleting_last_record(monkeypatch, tmp_path):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "storage-identifiers.db"))
    service = StorageService()
    try:
        first = service.create(name="first", storage_type="object")
        assert service.delete(first.storage_id) is True

        second = service.create(name="second", storage_type="object")

        assert second.storage_id != first.storage_id
        assert service.get(second.storage_id) is not None
    finally:
        service.database.service.close()
