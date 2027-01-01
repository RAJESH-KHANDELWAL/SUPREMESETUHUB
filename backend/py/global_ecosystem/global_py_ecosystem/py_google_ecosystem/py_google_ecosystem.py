"""Resolve local Google Python entry points without importing provider clients."""
import json
from pathlib import Path
from runpy import run_path

BASE = Path(__file__).resolve().parent
SCOPES = (
    "api", "cloud", "configuration", "core", "database", "dns", "engine",
    "integration", "model", "monitoring", "provider", "server", "storage",
    "master_governance_core", "provider_governance_core",
)


def resolve(scope: str) -> dict[str, str]:
    """Use only registered names. A route says nothing about account access."""
    if scope not in SCOPES:
        raise ValueError(f"Unknown Google scope: {scope}")
    base = BASE / "py_google_core_ecosystem" if scope.endswith("_governance_core") else BASE
    package = f"py_google_{scope}_ecosystem"
    route = run_path(str(base / package / f"{package}.py"))["ROUTE"]
    if route["scope"] != scope:
        raise ValueError(f"Google package mismatch: {scope}")
    return dict(route)


def inventory() -> dict[str, dict[str, str]]:
    return {scope: resolve(scope) for scope in SCOPES}


if __name__ == "__main__":
    print(json.dumps(inventory(), indent=2))
