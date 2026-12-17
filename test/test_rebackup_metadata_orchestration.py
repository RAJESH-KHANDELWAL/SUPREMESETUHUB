from __future__ import annotations

import pytest

from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.backup import BackupService
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.rebackup import RebackupService
from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.storage import StorageService


def test_rebackup_plan_requires_existing_source_and_target(monkeypatch, tmp_path):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "rebackup-validation.db"))
    backup = BackupService()
    storage = StorageService()
    rebackup = RebackupService()
    try:
        with pytest.raises(ValueError, match="Source backup not found"):
            rebackup.create_plan("missing-backup", "missing-storage")
    finally:
        rebackup.database.service.close()
        storage.database.service.close()
        backup.database.service.close()


def test_rebackup_plan_is_idempotent_and_does_not_claim_execution(monkeypatch, tmp_path):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "rebackup-plan.db"))
    backup = BackupService()
    storage = StorageService()
    rebackup = RebackupService()
    try:
        source = backup.create(name="source", backup_type="full", storage_id="source-store")
        target = storage.create(name="secondary", storage_type="object")

        first = rebackup.create_plan(source.backup_id, target.storage_id)
        second = rebackup.create_plan(source.backup_id, target.storage_id)

        assert first.rebackup_id == second.rebackup_id
        assert first.status == "PLANNED"
        assert first.to_dict()["execution_enabled"] is False
        assert rebackup.get(first.rebackup_id) is not None
        assert len(rebackup.list_all()) == 1
    finally:
        rebackup.database.service.close()
        storage.database.service.close()
        backup.database.service.close()


def test_rebackup_rejects_same_source_and_target_storage(monkeypatch, tmp_path):
    monkeypatch.setenv("SUPREME_DB_PATH", str(tmp_path / "rebackup-same-storage.db"))
    backup = BackupService()
    storage = StorageService()
    rebackup = RebackupService()
    try:
        source_storage = storage.create(name="source", storage_type="object")
        source = backup.create(
            name="source backup",
            backup_type="full",
            storage_id=source_storage.storage_id,
        )
        with pytest.raises(ValueError, match="must differ"):
            rebackup.create_plan(source.backup_id, source_storage.storage_id)
    finally:
        rebackup.database.service.close()
        storage.database.service.close()
        backup.database.service.close()

def test_rebackup_ecosystem_manager_reports_metadata_only_capability():
    from backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem.rebackup.global_ecosystem.global_rebackup_ecosystem.manager import (
        get_manager,
    )

    report = get_manager().health()
    assert report["healthy"], report
    assert report["implementation_status"] == "METADATA_ORCHESTRATION_ONLY"
    assert report["provider_operations_enabled"] is False
    assert report["execution_enabled"] is False
