"""Manifest contract test for py_backend_database_engine_ecosystem."""
from __future__ import annotations

from backend.py.global_ecosystem.global_py_ecosystem.py_backend_database_engine_ecosystem.py_backend_database_engine_ecosystem import PyBackendDatabaseEngineEcosystem
from pathlib import Path

def test_database_engine_manifest():
    m = PyBackendDatabaseEngineEcosystem.manifest()
    assert m["name"] == "py_backend_database_engine_ecosystem"
    assert m["layer"] == "database_engine"
    assert m["scope"] == "backend"
    assert m["language"] == "python"
    assert m["global"] is False
    assert m["ready"] is True
    assert Path(m["entry_file"]).is_file()
    assert Path(m["directory"]).is_dir()

import sqlite3

import pytest

from backend.database.engine import DatabaseEngine


def test_connect_enables_foreign_keys_and_supports_in_memory_database():
    engine = DatabaseEngine("sqlite:///:memory:")
    try:
        status = engine.connect()
        assert status["connected"] is True
        assert engine.connection is not None
        assert engine.connection.execute("PRAGMA foreign_keys").fetchone()[0] == 1
        engine.execute("CREATE TABLE parent (id INTEGER PRIMARY KEY)")
        engine.execute(
            "CREATE TABLE child (parent_id INTEGER REFERENCES parent(id))"
        )
        with pytest.raises(sqlite3.IntegrityError):
            engine.execute("INSERT INTO child (parent_id) VALUES (999)")
    finally:
        engine.disconnect()


def test_fetch_methods_and_ping_work_for_sqlite(tmp_path):
    engine = DatabaseEngine(f"sqlite:///{tmp_path / 'engine.db'}")
    try:
        assert engine.ping()["reachable"] is True
        engine.execute("CREATE TABLE sample (id INTEGER PRIMARY KEY, name TEXT)")
        engine.execute("INSERT INTO sample (name) VALUES (?)", ("Rajesh",))
        assert engine.fetch_one("SELECT name FROM sample WHERE id = ?", (1,)) == {
            "name": "Rajesh"
        }
        assert engine.fetch_all("SELECT name FROM sample") == [{"name": "Rajesh"}]
        assert engine.health()["health"] == "HEALTHY"
    finally:
        engine.disconnect()


def test_unsupported_driver_is_reported_truthfully_and_url_is_redacted():
    engine = DatabaseEngine("postgresql://admin:supersecret@db.example.test/app?token=private")
    config = engine.configuration()
    assert config["supported"] is False
    assert config["driver"] == "UNSUPPORTED"
    assert config["requested_driver"] == "POSTGRESQL"
    assert "supersecret" not in config["database_url"]
    assert "private" not in config["database_url"]
    assert engine.ping()["reachable"] is False
    with pytest.raises(NotImplementedError):
        engine.connect()


def test_disconnect_is_idempotent(tmp_path):
    engine = DatabaseEngine(f"sqlite:///{tmp_path / 'disconnect.db'}")
    engine.connect()
    assert engine.disconnect()["connected"] is False
    assert engine.disconnect()["connected"] is False



def test_explicit_transaction_commit_and_rollback(tmp_path):
    engine = DatabaseEngine(f"sqlite:///{tmp_path / 'atomic.db'}")
    try:
        engine.execute("CREATE TABLE sample (value TEXT NOT NULL)")

        engine.begin()
        engine.execute("INSERT INTO sample (value) VALUES (?)", ("committed",))
        assert engine.status()["transaction_active"] is True
        engine.commit()
        assert engine.status()["transaction_active"] is False

        engine.begin()
        engine.executemany(
            "INSERT INTO sample (value) VALUES (?)",
            [("rolled-back-one",), ("rolled-back-two",)],
        )
        engine.rollback()

        rows = engine.fetch_all("SELECT value FROM sample ORDER BY value")
        assert rows == [{"value": "committed"}]
    finally:
        engine.disconnect()


def test_transaction_context_commits_on_success_and_rolls_back_on_error(tmp_path):
    engine = DatabaseEngine(f"sqlite:///{tmp_path / 'context.db'}")
    try:
        engine.execute("CREATE TABLE sample (value TEXT NOT NULL)")

        with engine.transaction():
            engine.execute("INSERT INTO sample (value) VALUES (?)", ("kept",))

        assert engine.fetch_all("SELECT value FROM sample") == [{"value": "kept"}]

        with pytest.raises(RuntimeError):
            with engine.transaction():
                engine.execute("INSERT INTO sample (value) VALUES (?)", ("discarded",))
                raise RuntimeError("force rollback")

        assert engine.fetch_all("SELECT value FROM sample") == [{"value": "kept"}]
        assert engine.status()["transaction_active"] is False
    finally:
        engine.disconnect()


def test_transaction_rejects_nested_begin_and_cleans_up_failed_write(tmp_path):
    engine = DatabaseEngine(f"sqlite:///{tmp_path / 'failure.db'}")
    try:
        engine.execute("CREATE TABLE sample (value TEXT NOT NULL)")
        engine.begin()
        with pytest.raises(RuntimeError, match="already active"):
            engine.begin()

        with pytest.raises(sqlite3.OperationalError):
            engine.execute("INSERT INTO missing_table (value) VALUES (?)", ("x",))

        assert engine.status()["transaction_active"] is False
        assert engine.fetch_all("SELECT value FROM sample") == []
        with pytest.raises(RuntimeError, match="No active"):
            engine.commit()
    finally:
        engine.disconnect()


def test_disconnect_rolls_back_an_uncommitted_transaction(tmp_path):
    database_path = tmp_path / "disconnect-rollback.db"
    engine = DatabaseEngine(f"sqlite:///{database_path}")
    engine.execute("CREATE TABLE sample (value TEXT NOT NULL)")
    engine.begin()
    engine.execute("INSERT INTO sample (value) VALUES (?)", ("uncommitted",))
    engine.disconnect()

    reopened = DatabaseEngine(f"sqlite:///{database_path}")
    try:
        assert reopened.fetch_all("SELECT value FROM sample") == []
    finally:
        reopened.disconnect()
