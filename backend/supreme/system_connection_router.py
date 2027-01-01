"""Resolve configured SUPREME connection paths without enabling network access."""
import json
from pathlib import Path

_REGISTRY = Path(__file__).with_name("system_connection_registry.json")

def load_registry():
    return json.loads(_REGISTRY.read_text(encoding="utf-8"))

def resolve_connection(source, target, mode="DIRECT"):
    """Return a planned route; never imply authorization or live connectivity."""
    registry = load_registry()
    mode = mode.upper()
    for edge in registry["edges"]:
        if edge["source"] == source and edge["target"] == target:
            if mode not in edge["modes"]:
                raise ValueError("Unsupported connection mode")
            direct = [source, target]
            via = edge["indirect_via"]
            indirect = [source, via, target] if via else None
            if mode == "INDIRECT" and indirect is None:
                raise ValueError("No indirect intermediary configured")
            routes = [direct] if mode == "DIRECT" else [indirect] if mode == "INDIRECT" else [r for r in (direct, indirect) if r]
            return {"routes": routes, "mode": mode, "status": edge["status"], "authorized": False, "live": False}
    raise ValueError("Unknown connection pair")
