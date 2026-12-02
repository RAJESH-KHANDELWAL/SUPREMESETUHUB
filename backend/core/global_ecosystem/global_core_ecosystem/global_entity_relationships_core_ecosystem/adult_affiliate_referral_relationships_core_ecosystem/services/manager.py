"""Canonical services package compatibility facade for the CORE category."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any

COMPONENT = "services"
LEGACY_MODULE = "service"


class ServicesManager:
    def status(self) -> dict[str, Any]:
        return {
            "success": True,
            "component": COMPONENT,
            "ecosystem_type": "CORE",
            "compatibility_module": LEGACY_MODULE,
        }

    def load_compatibility_module(self) -> ModuleType:
        legacy_dir = Path(__file__).resolve().parent.parent / LEGACY_MODULE
        init_file = legacy_dir / "__init__.py"
        if not init_file.is_file():
            raise FileNotFoundError(f"Legacy package initializer not found: {init_file}")

        module_name = f"_global_entity_relationships_{'api' if kind=='API' else 'core'}_{LEGACY_MODULE}"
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
