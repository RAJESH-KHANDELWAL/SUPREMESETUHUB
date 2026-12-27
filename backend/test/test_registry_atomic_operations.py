from __future__ import annotations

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


@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_subtree_path_updates_are_atomic_and_preserve_nested_paths(
    registry_class, entry_class
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("child", "directory", "docs/guides", "owner"))
        registry.register(entry_class("nested", "file", "docs/guides/start.md", "owner"))
        registry.register(entry_class("sibling", "file", "notes.txt", "owner"))

        updated = registry.update_subtree_paths("root", "docs", "archive/docs")

        assert {entry.entity_id: entry.path for entry in updated} == {
            "root": "archive/docs",
            "child": "archive/docs/guides",
            "nested": "archive/docs/guides/start.md",
        }
        assert registry.require("sibling").path == "notes.txt"
    finally:
        database.disconnect()


@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_batch_path_updates_reject_duplicate_and_occupied_destinations(
    registry_class, entry_class
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("one", "file", "one.txt", "owner"))
        registry.register(entry_class("two", "file", "two.txt", "owner"))
        registry.register(entry_class("occupied", "file", "taken.txt", "owner"))

        with pytest.raises(ValueError, match="Duplicate destination"):
            registry.update_paths({"one": "same.txt", "two": "same.txt"})

        with pytest.raises(ValueError, match="already registered"):
            registry.update_paths({"one": "taken.txt"})

        assert registry.require("one").path == "one.txt"
        assert registry.require("two").path == "two.txt"
    finally:
        database.disconnect()


@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_subtree_removal_is_one_atomic_registry_operation(
    registry_class, entry_class
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("child", "directory", "docs/guides", "owner"))
        registry.register(entry_class("nested", "file", "docs/guides/start.md", "owner"))
        registry.register(entry_class("sibling", "file", "docs-old/keep.txt", "owner"))

        with pytest.raises(PermissionError, match="Explicit confirmation"):
            registry.remove_subtree("root", "docs")

        removed = registry.remove_subtree(
            "root",
            "docs",
            confirmation="REMOVE_SUBTREE:root",
        )

        assert set(removed) == {"root", "child", "nested"}
        assert [item["entity_id"] for item in registry.list_all()] == ["sibling"]
    finally:
        database.disconnect()


@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_subtree_removal_rolls_back_all_metadata_on_database_failure(
    registry_class, entry_class, monkeypatch
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("root", "directory", "docs", "owner"))
        registry.register(entry_class("child", "file", "docs/a.txt", "owner"))

        original_execute = database.execute

        def fail_delete(query, parameters=()):
            if query.lstrip().upper().startswith("DELETE FROM"):
                raise RuntimeError("simulated delete failure")
            return original_execute(query, parameters)

        monkeypatch.setattr(database, "execute", fail_delete)
        with pytest.raises(RuntimeError, match="simulated delete failure"):
            registry.remove_subtree(
                "root",
                "docs",
                confirmation="REMOVE_SUBTREE:root",
            )

        assert {item["entity_id"] for item in registry.list_all()} == {
            "root",
            "child",
        }
        assert registry.require("root").status == "active"
        assert registry.require("child").status == "active"
    finally:
        database.disconnect()



@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_batch_path_update_rolls_back_partial_database_failure(
    registry_class, entry_class, monkeypatch
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("one", "file", "one.txt", "owner"))
        registry.register(entry_class("two", "file", "two.txt", "owner"))

        original_execute = database.execute
        update_count = 0

        def fail_second_update(query, parameters=()):
            nonlocal update_count
            if query.lstrip().upper().startswith("UPDATE"):
                update_count += 1
                if update_count == 2:
                    raise RuntimeError("simulated second-row failure")
            return original_execute(query, parameters)

        monkeypatch.setattr(database, "execute", fail_second_update)
        with pytest.raises(RuntimeError, match="second-row failure"):
            registry.update_paths({"one": "renamed/one.txt", "two": "renamed/two.txt"})

        assert registry.require("one").path == "one.txt"
        assert registry.require("two").path == "two.txt"
    finally:
        database.disconnect()


@pytest.mark.parametrize(
    ("registry_class", "entry_class"),
    [
        (RootRegistry, RootRegistryEntry),
        (InfrastructureRegistry, InfrastructureRegistryEntry),
    ],
)
def test_batch_path_update_rejects_absolute_and_traversal_paths(
    registry_class, entry_class
):
    database = DatabaseEngine("sqlite:///:memory:")
    registry = registry_class(database=database)
    try:
        registry.register(entry_class("one", "file", "one.txt", "owner"))
        with pytest.raises(ValueError, match="safe relative"):
            registry.update_paths({"one": "../outside.txt"})
        with pytest.raises(ValueError, match="safe relative"):
            registry.update_paths({"one": "/outside.txt"})
        assert registry.require("one").path == "one.txt"
    finally:
        database.disconnect()
