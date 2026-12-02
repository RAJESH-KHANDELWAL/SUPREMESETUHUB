"""Canonical services package facade for the CORE category."""
from __future__ import annotations
from importlib import import_module
from typing import Any

COMPONENT = "services"
LEGACY_MODULE = "service"

class ServicesManager:
    def status(self) -> dict[str, Any]:
        return {"success": True, "component": COMPONENT, "ecosystem_type": "CORE", "compatibility_module": LEGACY_MODULE}

    def load_compatibility_module(self):
        package = __package__.rsplit(".", 1)[0]
        return import_module(f"{package}.{LEGACY_MODULE}")

def get_manager() -> ServicesManager:
    return ServicesManager()
