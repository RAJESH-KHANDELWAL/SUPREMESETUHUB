"""Backend Python ecosystem module descriptor for py_backend_infrastructure_operating_system_ecosystem."""
from __future__ import annotations

from pathlib import Path


class PyBackendInfrastructureOperatingSystemEcosystem:
    NAME = "py_backend_infrastructure_operating_system_ecosystem"
    LAYER = "infrastructure"
    SCOPE = "backend"
    LANGUAGE = "python"
    GLOBAL = False

    @classmethod
    def manifest(cls) -> dict[str, object]:
        return {
            "name": cls.NAME,
            "layer": cls.LAYER,
            "scope": cls.SCOPE,
            "language": cls.LANGUAGE,
            "global": cls.GLOBAL,
            "directory": str(Path(__file__).resolve().parent),
            "entry_file": str(Path(__file__).resolve()),
            "ready": Path(__file__).is_file(),
        }
