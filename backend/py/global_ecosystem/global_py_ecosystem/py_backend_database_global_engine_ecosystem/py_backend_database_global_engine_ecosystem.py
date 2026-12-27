"""Backend Python global ecosystem module descriptor for py_backend_database_global_engine_ecosystem."""
from __future__ import annotations

from pathlib import Path


class PyBackendDatabaseGlobalEngineEcosystem:
    NAME = "py_backend_database_global_engine_ecosystem"
    LAYER = "database_global_engine"
    SCOPE = "backend"
    LANGUAGE = "python"
    GLOBAL = True

    @classmethod
    def manifest(cls) -> dict[str, object]:
        entry_file = Path(__file__).resolve()
        return {
            "name": cls.NAME,
            "layer": cls.LAYER,
            "scope": cls.SCOPE,
            "language": cls.LANGUAGE,
            "global": cls.GLOBAL,
            "directory": str(entry_file.parent),
            "entry_file": str(entry_file),
            "ready": entry_file.is_file(),
        }
