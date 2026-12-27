"""
MAIN BASE FOUNDATION
Central Persistent Foundation Registry

Maintains the canonical persistent registry of entities
belonging to MAIN-BASE-FOUNDATION.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional

from backend.database.engine import DatabaseEngine


@dataclass
class RegistryEntry:
    entity_id: str
    entity_type: str
    path: str
    identity_id: str
    status: str = "active"
    created_at: str = ""
    updated_at: str = ""

    def __post_init__(self):
        now = datetime.now(timezone.utc).isoformat()

        if not self.created_at:
            self.created_at = now

        if not self.updated_at:
            self.updated_at = now

    def to_dict(self) -> dict:
        return {
            "entity_id": self.entity_id,
            "entity_type": self.entity_type,
            "path": self.path,
            "identity_id": self.identity_id,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class FoundationRegistry:
    """
    Persistent registry for MAIN-BASE-FOUNDATION.

    Filesystem remains the source of truth for physical files
    and directories. The registry stores their stable metadata.
    """

    TABLE_NAME = "infrastructure_registry"

    def __init__(
        self,
        database: Optional[DatabaseEngine] = None,
    ):
        self.database = database or DatabaseEngine()
        self._initialize()

    def _initialize(self) -> None:
        """Create the registry table when required."""

        self.database.create_table(
            f"""
            CREATE TABLE IF NOT EXISTS {self.TABLE_NAME} (
                entity_id TEXT PRIMARY KEY,
                entity_type TEXT NOT NULL,
                path TEXT NOT NULL,
                identity_id TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'active',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )

        self.database.execute(
            f"""
            CREATE INDEX IF NOT EXISTS
            idx_{self.TABLE_NAME}_path
            ON {self.TABLE_NAME}(path)
            """
        )

    def register(self, entry: RegistryEntry) -> RegistryEntry:
        """Register a new entity."""

        existing = self.get(entry.entity_id)

        if existing is not None:
            raise ValueError(
                f"Entity already registered: {entry.entity_id}"
            )

        self.database.execute(
            f"""
            INSERT INTO {self.TABLE_NAME} (
                entity_id,
                entity_type,
                path,
                identity_id,
                status,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entry.entity_id,
                entry.entity_type,
                entry.path,
                entry.identity_id,
                entry.status,
                entry.created_at,
                entry.updated_at,
            ),
        )

        return entry

    def get(
        self,
        entity_id: str,
    ) -> Optional[RegistryEntry]:
        """Return one registry entry."""

        row = self.database.fetch_one(
            f"""
            SELECT
                entity_id,
                entity_type,
                path,
                identity_id,
                status,
                created_at,
                updated_at
            FROM {self.TABLE_NAME}
            WHERE entity_id = ?
            """,
            (entity_id,),
        )

        if row is None:
            return None

        return RegistryEntry(
            entity_id=row["entity_id"],
            entity_type=row["entity_type"],
            path=row["path"],
            identity_id=row["identity_id"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def require(
        self,
        entity_id: str,
    ) -> RegistryEntry:
        """Return an entry or raise KeyError."""

        entry = self.get(entity_id)

        if entry is None:
            raise KeyError(
                f"Entity not found: {entity_id}"
            )

        return entry

    def update_path(
        self,
        entity_id: str,
        path: str,
    ) -> RegistryEntry:
        """Update an entity's filesystem path."""

        entry = self.require(entity_id)

        updated_at = datetime.now(
            timezone.utc
        ).isoformat()

        self.database.execute(
            f"""
            UPDATE {self.TABLE_NAME}
            SET
                path = ?,
                updated_at = ?
            WHERE entity_id = ?
            """,
            (
                path,
                updated_at,
                entity_id,
            ),
        )

        entry.path = path
        entry.updated_at = updated_at

        return entry

    def update_paths(self, updates: dict[str, str]) -> list[RegistryEntry]:
        """Atomically update multiple registry paths after collision checks."""
        if not updates:
            return []

        normalized_updates = {}
        for entity_id, path in updates.items():
            normalized = str(path or "").replace("\\", "/")
            parts = normalized.split("/")
            if (
                not normalized
                or normalized.startswith("/")
                or any(part in {"", ".", ".."} for part in parts)
            ):
                raise ValueError("Registry paths must be safe relative paths.")
            normalized_updates[entity_id] = normalized
        updates = normalized_updates

        if len(set(updates.values())) != len(updates):
            raise ValueError("Duplicate destination paths are not allowed.")

        existing_entries = {item["entity_id"]: item for item in self.list_all()}
        missing_ids = set(updates) - set(existing_entries)
        if missing_ids:
            raise KeyError(f"Registry entities not found: {sorted(missing_ids)}")

        affected_ids = set(updates)
        occupied = {
            item["path"]: item["entity_id"]
            for item in existing_entries.values()
            if item["entity_id"] not in affected_ids
        }
        collisions = {
            path: occupied[path]
            for path in updates.values()
            if path in occupied
        }
        if collisions:
            raise ValueError(f"Destination paths already registered: {collisions}")

        updated_at = datetime.now(timezone.utc).isoformat()
        with self.database.transaction():
            for entity_id, path in updates.items():
                self.database.execute(
                    f"""
                    UPDATE {self.TABLE_NAME}
                    SET path = ?, updated_at = ?
                    WHERE entity_id = ?
                    """,
                    (path, updated_at, entity_id),
                )

        return [self.require(entity_id) for entity_id in updates]

    def update_subtree_paths(
        self,
        entity_id: str,
        old_path: str,
        new_path: str,
    ) -> list[RegistryEntry]:
        """Atomically update a directory entry and its registered descendants."""
        root_entry = self.require(entity_id)
        if root_entry.path != old_path:
            raise ValueError(
                f"Registry path changed for {entity_id}: expected {old_path!r}, "
                f"found {root_entry.path!r}"
            )
        if not new_path or new_path.startswith("/"):
            raise ValueError("Destination path must be a non-empty relative path.")

        normalized_old = old_path.rstrip("/")
        prefix = normalized_old + "/"
        updates = {entity_id: new_path}
        for item in self.list_all():
            item_path = item["path"]
            if item["entity_id"] != entity_id and item_path.startswith(prefix):
                updates[item["entity_id"]] = (
                    new_path.rstrip("/") + item_path[len(normalized_old):]
                )
        return self.update_paths(updates)

    def update(
        self,
        entity_id: str,
        **changes,
    ) -> RegistryEntry:
        """Update allowed registry metadata."""

        entry = self.require(entity_id)

        allowed_fields = {
            "entity_type",
            "path",
            "identity_id",
            "status",
        }

        unknown_fields = (
            set(changes.keys()) - allowed_fields
        )

        if unknown_fields:
            raise ValueError(
                f"Unknown registry fields: "
                f"{sorted(unknown_fields)}"
            )

        if not changes:
            return entry

        updated_at = datetime.now(
            timezone.utc
        ).isoformat()

        assignments = []
        parameters = []

        for field in allowed_fields:
            if field in changes:
                assignments.append(
                    f"{field} = ?"
                )
                parameters.append(
                    changes[field]
                )

                setattr(
                    entry,
                    field,
                    changes[field],
                )

        assignments.append(
            "updated_at = ?"
        )
        parameters.append(updated_at)

        parameters.append(entity_id)

        self.database.execute(
            f"""
            UPDATE {self.TABLE_NAME}
            SET {", ".join(assignments)}
            WHERE entity_id = ?
            """,
            tuple(parameters),
        )

        entry.updated_at = updated_at

        return entry

    def remove(
        self,
        entity_id: str,
        *,
        confirmation: Optional[str] = None,
    ) -> bool:
        """Remove only a missing entity after explicit confirmation.

        This is an accidental-operation guard, not an identity or
        authorization system. Callers must enforce authorization separately.
        """
        expected = f"REMOVE:{entity_id}"
        if confirmation != expected:
            raise PermissionError(
                f"Explicit confirmation required: {expected}"
            )

        entry = self.require(entity_id)
        if entry.status != "missing":
            raise PermissionError(
                "Only entries marked 'missing' may be removed."
            )

        self.database.execute(
            f"""
            DELETE FROM {self.TABLE_NAME}
            WHERE entity_id = ?
            """,
            (entity_id,),
        )

        return True

    def remove_subtree(
        self,
        entity_id: str,
        root_path: str,
        *,
        confirmation: Optional[str] = None,
    ) -> list[str]:
        """Atomically remove a registered entity and all path descendants."""
        expected = f"REMOVE_SUBTREE:{entity_id}"
        if confirmation != expected:
            raise PermissionError(
                f"Explicit confirmation required: {expected}"
            )

        root_entry = self.require(entity_id)
        if root_entry.path != root_path:
            raise ValueError(
                f"Registry path changed for {entity_id}: expected {root_path!r}, "
                f"found {root_entry.path!r}"
            )

        normalized_root = root_path.rstrip("/")
        prefix = normalized_root + "/"
        entity_ids = [entity_id]
        for item in self.list_all():
            if item["entity_id"] != entity_id and item["path"].startswith(prefix):
                entity_ids.append(item["entity_id"])

        with self.database.transaction():
            placeholders = ", ".join("?" for _ in entity_ids)
            self.database.execute(
                f"UPDATE {self.TABLE_NAME} SET status = 'missing' "
                f"WHERE entity_id IN ({placeholders})",
                tuple(entity_ids),
            )
            self.database.execute(
                f"DELETE FROM {self.TABLE_NAME} "
                f"WHERE entity_id IN ({placeholders})",
                tuple(entity_ids),
            )
        return entity_ids

    def find_by_path(
        self,
        path: str,
    ) -> Optional[RegistryEntry]:
        """Find an entity by filesystem path."""

        row = self.database.fetch_one(
            f"""
            SELECT
                entity_id,
                entity_type,
                path,
                identity_id,
                status,
                created_at,
                updated_at
            FROM {self.TABLE_NAME}
            WHERE path = ?
            """,
            (path,),
        )

        if row is None:
            return None

        return RegistryEntry(
            entity_id=row["entity_id"],
            entity_type=row["entity_type"],
            path=row["path"],
            identity_id=row["identity_id"],
            status=row["status"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def list_all(self) -> list[dict]:
        """Return every registered entity."""

        rows = self.database.fetch_all(
            f"""
            SELECT
                entity_id,
                entity_type,
                path,
                identity_id,
                status,
                created_at,
                updated_at
            FROM {self.TABLE_NAME}
            ORDER BY path COLLATE NOCASE
            """
        )

        return [
            {
                "entity_id": row["entity_id"],
                "entity_type": row["entity_type"],
                "path": row["path"],
                "identity_id": row["identity_id"],
                "status": row["status"],
                "created_at": row["created_at"],
                "updated_at": row["updated_at"],
            }
            for row in rows
        ]

    def count(self) -> int:
        """Return the number of registered entities."""

        row = self.database.fetch_one(
            f"""
            SELECT COUNT(*) AS total
            FROM {self.TABLE_NAME}
            """
        )

        return int(row["total"])

    def clear(
        self,
        *,
        confirmation: Optional[str] = None,
    ) -> None:
        """Clear the registry only after an explicit typed confirmation.

        This is an accidental-operation guard, not an identity or
        authorization system. Callers must enforce authorization separately.
        """
        expected = "CLEAR:ALL:INFRASTRUCTURE:REGISTRY"
        if confirmation != expected:
            raise PermissionError(
                f"Explicit confirmation required: {expected}"
            )

        self.database.execute(
            f"""
            DELETE FROM {self.TABLE_NAME}
            """
        )


registry = FoundationRegistry()


__all__ = [
    "RegistryEntry",
    "FoundationRegistry",
    "registry",
]
