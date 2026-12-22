"""Read-only resolver for consolidated Adobe Core product aliases."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_REGISTRY_PATH = Path(__file__).with_name("ADOBE_PRODUCT_ALIAS_REGISTRY.json")


def load_product_alias_registry() -> dict[str, Any]:
    """Load the checked-in Adobe alias registry without network access."""
    with _REGISTRY_PATH.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def get_product_alias(alias_directory: str) -> dict[str, Any] | None:
    """Return the alias record for a former package directory, if present."""
    for record in load_product_alias_registry().get("aliases", []):
        if record.get("alias_directory") == alias_directory:
            return record
    return None


def validate_product_alias_registry() -> list[str]:
    """Return structural validation errors; an empty list means valid metadata."""
    errors: list[str] = []
    registry = load_product_alias_registry()
    aliases = registry.get("aliases", [])
    if registry.get("provider") != "Adobe":
        errors.append("provider must be Adobe")
    if registry.get("alias_count") != len(aliases):
        errors.append("alias_count does not match aliases length")
    names = [item.get("alias_directory") for item in aliases]
    if len(names) != len(set(names)):
        errors.append("alias_directory values must be unique")
    for index, item in enumerate(aliases):
        if not item.get("official_name"):
            errors.append(f"alias[{index}] is missing official_name")
        if not item.get("canonical_target_directories"):
            errors.append(f"alias[{index}] is missing canonical targets")
    return errors
