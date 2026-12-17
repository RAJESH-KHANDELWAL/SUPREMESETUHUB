import pytest

from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.runtime_store import SQLiteExecutionStore


def _record(execution_id="exec-1", tenant_id="tenant-a", status="RUNNING"):
    return {
        "execution_id": execution_id,
        "tenant_id": tenant_id,
        "actor_id": "actor-a",
        "module_id": "drive",
        "capability": "READ_FILES",
        "operation": "files.list",
        "status": status,
        "started_at": "2026-12-11T00:00:00+00:00",
        "finished_at": None,
        "error_code": None,
    }


def test_execution_store_persists_and_updates_lifecycle_by_tenant(tmp_path):
    store = SQLiteExecutionStore(tmp_path / "runtime.sqlite3")
    record = _record()
    store.save_execution(record)
    record.update(status="SUCCEEDED", finished_at="2026-12-11T00:00:01+00:00")
    store.save_execution(record)

    saved = store.get_execution("tenant-a", "exec-1")
    assert saved["status"] == "SUCCEEDED"
    assert saved["finished_at"] == "2026-12-11T00:00:01+00:00"
    assert store.get_execution("tenant-b", "exec-1") is None


def test_execution_id_collision_cannot_overwrite_another_tenant(tmp_path):
    store = SQLiteExecutionStore(tmp_path / "runtime.sqlite3")
    store.save_execution(_record(tenant_id="tenant-a"))
    other_tenant = _record(tenant_id="tenant-b", status="FAILED")
    store.save_execution(other_tenant)

    assert store.get_execution("tenant-a", "exec-1")["status"] == "RUNNING"
    assert store.get_execution("tenant-b", "exec-1") is None


def test_execution_list_is_tenant_scoped_and_limit_is_bounded(tmp_path):
    store = SQLiteExecutionStore(tmp_path / "runtime.sqlite3")
    store.save_execution(_record("exec-a", "tenant-a"))
    store.save_execution(_record("exec-b", "tenant-b"))
    assert [row["execution_id"] for row in store.list_executions("tenant-a")] == ["exec-a"]
    with pytest.raises(ValueError, match="LIMIT_MUST_BE_BETWEEN_1_AND_1000"):
        store.list_executions("tenant-a", limit=0)


def test_execution_store_rejects_incomplete_records(tmp_path):
    store = SQLiteExecutionStore(tmp_path / "runtime.sqlite3")
    with pytest.raises(ValueError, match="INVALID_GOOGLE_EXECUTION_RECORD"):
        store.save_execution({"execution_id": "incomplete"})
