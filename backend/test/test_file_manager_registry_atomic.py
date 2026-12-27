from __future__ import annotations

import importlib
import pytest

from backend.database.engine import DatabaseEngine
from foundation.global_ecosystem.global_foundation_ecosystem.registry.registry import (
    FoundationRegistry as RootRegistry,
    RegistryEntry as RootRegistryEntry,
)
from infrastructure.global_ecosystem.global_infrastructure_ecosystem.registry.registry import (
    FoundationRegistry as InfrastructureRegistry,
    RegistryEntry as InfrastructureRegistryEntry,
)


class AllowAllAccess:
    def authorize_path(self, **kwargs):
        return True

    def authorize_destination(self, **kwargs):
        return True


class NoopAudit:
    def record(self, **kwargs):
        return None


CASES = [
    (
        "foundation.global_ecosystem.global_foundation_ecosystem.file_manager.manager",
        RootRegistry,
        RootRegistryEntry,
    ),
    (
        "infrastructure.global_ecosystem.global_infrastructure_ecosystem.file_manager.manager",
        InfrastructureRegistry,
        InfrastructureRegistryEntry,
    ),
]


@pytest.mark.parametrize("module_name,registry_class,entry_class", CASES)
def test_file_manager_rename_updates_nested_registry_paths(
    tmp_path, monkeypatch, module_name, registry_class, entry_class
):
    module = importlib.import_module(module_name)
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    monkeypatch.setattr(module, "registry", registry)
    monkeypatch.setattr(module, "access_controller", AllowAllAccess())
    monkeypatch.setattr(module, "audit_log", NoopAudit())

    try:
        nested = tmp_path / "docs" / "guides"
        nested.mkdir(parents=True)
        (nested / "start.md").write_text("hello", encoding="utf-8")
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("child", "directory", "docs/guides", "owner"))
        registry.register(entry_class("file", "file", "docs/guides/start.md", "owner"))

        manager = module.FileManager(str(tmp_path))
        assert manager.rename("root", "archive/docs", "subject") == "archive/docs"

        assert (tmp_path / "archive" / "docs" / "guides" / "start.md").is_file()
        assert registry.require("root").path == "archive/docs"
        assert registry.require("child").path == "archive/docs/guides"
        assert registry.require("file").path == "archive/docs/guides/start.md"
    finally:
        database.disconnect()


@pytest.mark.parametrize("module_name,registry_class,entry_class", CASES)
def test_file_manager_delete_removes_nested_filesystem_and_registry_entries(
    tmp_path, monkeypatch, module_name, registry_class, entry_class
):
    module = importlib.import_module(module_name)
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    monkeypatch.setattr(module, "registry", registry)
    monkeypatch.setattr(module, "access_controller", AllowAllAccess())
    monkeypatch.setattr(module, "audit_log", NoopAudit())

    try:
        nested = tmp_path / "docs" / "guides"
        nested.mkdir(parents=True)
        (nested / "start.md").write_text("hello", encoding="utf-8")
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("child", "directory", "docs/guides", "owner"))
        registry.register(entry_class("file", "file", "docs/guides/start.md", "owner"))

        manager = module.FileManager(str(tmp_path))
        assert manager.delete("root", "subject") is True

        assert not (tmp_path / "docs").exists()
        assert registry.list_all() == []
    finally:
        database.disconnect()


@pytest.mark.parametrize("module_name,registry_class,entry_class", CASES)
def test_file_manager_restores_filesystem_when_registry_batch_fails(
    tmp_path, monkeypatch, module_name, registry_class, entry_class
):
    module = importlib.import_module(module_name)
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    monkeypatch.setattr(module, "registry", registry)
    monkeypatch.setattr(module, "access_controller", AllowAllAccess())
    monkeypatch.setattr(module, "audit_log", NoopAudit())

    try:
        source = tmp_path / "docs"
        source.mkdir()
        (source / "start.md").write_text("hello", encoding="utf-8")
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("file", "file", "docs/start.md", "owner"))

        def fail_batch(*args, **kwargs):
            raise RuntimeError("simulated registry failure")

        monkeypatch.setattr(registry, "update_subtree_paths", fail_batch)
        manager = module.FileManager(str(tmp_path))

        with pytest.raises(RuntimeError, match="simulated registry failure"):
            manager.rename("root", "renamed", "subject")

        assert (tmp_path / "docs" / "start.md").is_file()
        assert not (tmp_path / "renamed").exists()
        assert registry.require("root").path == "docs"
        assert registry.require("file").path == "docs/start.md"
    finally:
        database.disconnect()


@pytest.mark.parametrize("module_name,registry_class,entry_class", CASES)
def test_file_manager_reports_filesystem_rollback_failure(
    tmp_path, monkeypatch, module_name, registry_class, entry_class
):
    module = importlib.import_module(module_name)
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    monkeypatch.setattr(module, "registry", registry)
    monkeypatch.setattr(module, "access_controller", AllowAllAccess())
    monkeypatch.setattr(module, "audit_log", NoopAudit())

    try:
        (tmp_path / "docs").mkdir()
        registry.register(entry_class("root", "directory", "docs", "owner"))

        def fail_batch(*args, **kwargs):
            raise RuntimeError("simulated registry failure")

        def fail_rollback(*args, **kwargs):
            raise OSError("simulated filesystem rollback failure")

        monkeypatch.setattr(registry, "update_subtree_paths", fail_batch)
        monkeypatch.setattr(module.shutil, "move", fail_rollback)
        manager = module.FileManager(str(tmp_path))

        with pytest.raises(RuntimeError, match="filesystem rollback also failed"):
            manager.rename("root", "renamed", "subject")

        # The failure is explicit; the staged path remains available for reconciliation.
        assert (tmp_path / "renamed").is_dir()
        assert registry.require("root").path == "docs"
    finally:
        database.disconnect()



@pytest.mark.parametrize("module_name,registry_class,entry_class", CASES)
def test_file_manager_move_updates_entire_registered_subtree(
    tmp_path, monkeypatch, module_name, registry_class, entry_class
):
    module = importlib.import_module(module_name)
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    monkeypatch.setattr(module, "registry", registry)
    monkeypatch.setattr(module, "access_controller", AllowAllAccess())
    monkeypatch.setattr(module, "audit_log", NoopAudit())

    try:
        nested = tmp_path / "source" / "nested"
        nested.mkdir(parents=True)
        (nested / "item.txt").write_text("data", encoding="utf-8")
        registry.register(entry_class("root", "directory", "source", "owner"))
        registry.register(entry_class("nested", "directory", "source/nested", "owner"))
        registry.register(entry_class("item", "file", "source/nested/item.txt", "owner"))

        manager = module.FileManager(str(tmp_path))
        assert manager.move("root", "destination/source", "subject") == "destination/source"

        assert (tmp_path / "destination" / "source" / "nested" / "item.txt").is_file()
        assert registry.require("root").path == "destination/source"
        assert registry.require("nested").path == "destination/source/nested"
        assert registry.require("item").path == "destination/source/nested/item.txt"
    finally:
        database.disconnect()
