"""Canonical services facade for CORE adult_content_distribution_licensing_relationships_core_ecosystem entity relationships."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

COMPONENT = "services"
ECOSYSTEM_TYPE = "CORE"
CATEGORY_DIRECTORY = "adult_content_distribution_licensing_relationships_core_ecosystem"
LEGACY_MODULE = "service"


class ServicesManager:
    """Read-only component facade; domain behavior remains in the shared CORE/API contracts."""

    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "ecosystem_type": ECOSYSTEM_TYPE,
            "category": CATEGORY_DIRECTORY,
            "component": COMPONENT,
            "compatibility_module": LEGACY_MODULE,
            "implementation_status": "STRUCTURAL_COMPATIBILITY_FACADE",
            "persistence_enabled": False,
            "live_integration_verified": False,
        }

    def load_compatibility_module(self) -> ModuleType:
        category_root = Path(__file__).resolve().parent.parent
        legacy_dir = category_root / LEGACY_MODULE
        init_file = legacy_dir / "__init__.py"
        if not init_file.is_file():
            raise FileNotFoundError(f"Legacy package initializer not found: {init_file}")

        module_name = (
            f"_ger_{ECOSYSTEM_TYPE.lower()}_{CATEGORY_DIRECTORY}_{LEGACY_MODULE}"
        )
        existing = sys.modules.get(module_name)
        if existing is not None:
            return existing

        spec = importlib.util.spec_from_file_location(
            module_name,
            init_file,
            submodule_search_locations=[str(legacy_dir)],
        )
        if spec is None or spec.loader is None:
            raise ImportError(f"Unable to load legacy package: {legacy_dir}")

        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        try:
            spec.loader.exec_module(module)
        except Exception:
            sys.modules.pop(module_name, None)
            raise
        return module


def get_manager() -> ServicesManager:
    return ServicesManager()


__all__ = ["ServicesManager", "get_manager"]
