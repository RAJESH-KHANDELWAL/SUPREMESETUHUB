"""SQLite JSON repository for durable Google ecosystem records."""
import json
import sqlite3
from typing import Any

class SQLiteJSONRepository:
    def __init__(self, database_path: str) -> None:
        self.connection = sqlite3.connect(database_path)
        self.connection.execute("""CREATE TABLE IF NOT EXISTS google_records (
            namespace TEXT NOT NULL, record_key TEXT NOT NULL, payload TEXT NOT NULL,
            PRIMARY KEY(namespace, record_key))""")
        self.connection.commit()

    def put(self, namespace: str, key: str, value: dict[str, Any]) -> None:
        payload = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        with self.connection:
            self.connection.execute(
                "INSERT INTO google_records(namespace,record_key,payload) VALUES(?,?,?) "
                "ON CONFLICT(namespace,record_key) DO UPDATE SET payload=excluded.payload",
                (namespace, key, payload))

    def get(self, namespace: str, key: str) -> dict[str, Any] | None:
        row = self.connection.execute(
            "SELECT payload FROM google_records WHERE namespace=? AND record_key=?",
            (namespace, key)).fetchone()
        return json.loads(row[0]) if row else None

    def close(self) -> None:
        self.connection.close()
