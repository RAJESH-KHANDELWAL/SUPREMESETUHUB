"""
Infrastructure filesystem synchronization engine.

The filesystem is scanned completely before registry changes are applied.
Missing paths are marked for review; registry records are never deleted
automatically by synchronization.
"""

import os
from pathlib import Path

from infrastructure.registry.registry import RegistryEntry, registry


class SyncEngine:
    """Synchronize one layer's filesystem metadata with its registry."""

    def __init__(self, root: str):
        self.root = Path(root).resolve()

    def _resolve(self, path: str) -> Path:
        """Resolve a path and reject paths outside this synchronization root."""
        candidate = Path(path)
        if not candidate.is_absolute():
            candidate = self.root / candidate

        resolved = candidate.resolve()
        try:
            resolved.relative_to(self.root)
        except ValueError as error:
            raise ValueError(
                f"Path is outside infrastructure root: {path}"
            ) from error

        return resolved

    def _relative(self, path: Path) -> str:
        """Return a normalized path relative to this synchronization root."""
        return path.relative_to(self.root).as_posix()

    @staticmethod
    def _raise_scan_error(error: OSError) -> None:
        """Abort synchronization rather than treating a partial scan as complete."""
        raise error

    def scan_filesystem(self) -> dict[str, str]:
        """Return readable files and folders under the configured root."""
        if not self.root.exists():
            raise FileNotFoundError(
                f"Infrastructure root does not exist: {self.root}"
            )

        if not self.root.is_dir():
            raise NotADirectoryError(
                f"Infrastructure root is not a directory: {self.root}"
            )

        items: dict[str, str] = {}

        for current_root, directories, files in os.walk(
            self.root,
            topdown=True,
            onerror=self._raise_scan_error,
            followlinks=False,
        ):
            current_path = Path(current_root)
            directories[:] = sorted(
                name
                for name in directories
                if name != ".git"
                and not (current_path / name).is_symlink()
            )

            for name in directories:
                path = current_path / name
                items[self._relative(path)] = "folder"

            for name in sorted(files):
                path = current_path / name
                if path.is_symlink():
                    continue
                if path.is_file():
                    items[self._relative(path)] = "file"

        return items

    def synchronize(self) -> dict:
        """
        Register new items, reactivate returned items, and flag missing items.

        This operation never deletes registry records.
        """
        # Complete the scan first. If scanning fails, do not mutate the registry.
        filesystem = self.scan_filesystem()
        entries = registry.list_all()

        registry_by_path = {
            entry["path"]: entry
            for entry in entries
            if entry.get("path")
        }

        filesystem_paths = set(filesystem)
        registered_paths = set(registry_by_path)
        registered = 0
        updated = 0
        missing = 0

        for path in sorted(filesystem_paths - registered_paths):
            entity_id = f"filesystem:{path}"
            entry = RegistryEntry(
                entity_id=entity_id,
                entity_type=filesystem[path],
                path=path,
                identity_id=entity_id,
                status="active",
            )
            registry.register(entry)
            registered += 1

        for path in sorted(filesystem_paths & registered_paths):
            entry = registry_by_path[path]
            changes = {}

            if entry.get("status") != "active":
                changes["status"] = "active"
            if entry.get("entity_type") != filesystem[path]:
                changes["entity_type"] = filesystem[path]

            if changes:
                registry.update(entry["entity_id"], **changes)
                updated += 1

        for path in sorted(registered_paths - filesystem_paths):
            entry = registry_by_path[path]
            if entry.get("status") != "missing":
                registry.update(entry["entity_id"], status="missing")
                updated += 1
            missing += 1

        return {
            "root": str(self.root),
            "filesystem_items": len(filesystem),
            "registered": registered,
            "updated": updated,
            "missing": missing,
            "removed": 0,
            "status": (
                "SYNCHRONIZED_WITH_MISSING"
                if missing
                else "SYNCHRONIZED"
            ),
        }


__all__ = ["SyncEngine"]
