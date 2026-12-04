"""Tenant-scoped durable execution metadata storage for the Google runtime."""
from __future__ import annotations
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from threading import RLock
from typing import Any, Iterator

class SQLiteExecutionStore:
    """Persist execution metadata on the application server, never API secrets.

    Configure GOOGLE_STORAGE_RUNTIME_DB to a durable mounted volume in production.
    The local ./var default is for development deployments.
    """
    def __init__(self, database_path: str | os.PathLike[str] | None = None) -> None:
        self.database_path = str(database_path or os.getenv("GOOGLE_STORAGE_RUNTIME_DB","var/google_storage_runtime.sqlite3"))
        if self.database_path == ":memory:":
            raise ValueError("DURABLE_DATABASE_PATH_REQUIRED")
        Path(self.database_path).expanduser().resolve().parent.mkdir(parents=True,exist_ok=True)
        self._lock = RLock()
        self._initialize()

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        connection=sqlite3.connect(self.database_path,timeout=10)
        connection.row_factory=sqlite3.Row
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._lock,self._connection() as connection:
            connection.execute("""CREATE TABLE IF NOT EXISTS google_execution_records (
                execution_id TEXT PRIMARY KEY, tenant_id TEXT NOT NULL, actor_id TEXT NOT NULL,
                module_id TEXT NOT NULL, capability TEXT NOT NULL, operation TEXT NOT NULL,
                status TEXT NOT NULL, started_at TEXT NOT NULL, finished_at TEXT, error_code TEXT)""")
            connection.execute("""CREATE INDEX IF NOT EXISTS idx_google_execution_tenant_started
                ON google_execution_records (tenant_id, started_at DESC)""")

    def save_execution(self, record: dict[str, Any]) -> None:
        required=("execution_id","tenant_id","actor_id","module_id","capability","operation","status","started_at")
        if not isinstance(record,dict) or any(not record.get(key) for key in required):
            raise ValueError("INVALID_GOOGLE_EXECUTION_RECORD")
        values=tuple(record.get(key) for key in required)+(record.get("finished_at"),record.get("error_code"))
        with self._lock,self._connection() as connection:
            connection.execute("""INSERT INTO google_execution_records
                (execution_id,tenant_id,actor_id,module_id,capability,operation,status,started_at,finished_at,error_code)
                VALUES (?,?,?,?,?,?,?,?,?,?) ON CONFLICT(execution_id) DO UPDATE SET
                status=excluded.status,finished_at=excluded.finished_at,error_code=excluded.error_code
                WHERE google_execution_records.tenant_id=excluded.tenant_id""",values)

    def get_execution(self,tenant_id: str,execution_id: str) -> dict[str,Any] | None:
        with self._lock,self._connection() as connection:
            row=connection.execute("SELECT * FROM google_execution_records WHERE tenant_id=? AND execution_id=?",
                                   (tenant_id,execution_id)).fetchone()
        return dict(row) if row else None

    def list_executions(self,tenant_id: str,*,limit: int=100) -> list[dict[str,Any]]:
        if not isinstance(limit,int) or limit<1 or limit>1000:
            raise ValueError("LIMIT_MUST_BE_BETWEEN_1_AND_1000")
        with self._lock,self._connection() as connection:
            rows=connection.execute("""SELECT * FROM google_execution_records WHERE tenant_id=?
                ORDER BY started_at DESC LIMIT ?""",(tenant_id,limit)).fetchall()
        return [dict(row) for row in rows]

__all__=["SQLiteExecutionStore"]
