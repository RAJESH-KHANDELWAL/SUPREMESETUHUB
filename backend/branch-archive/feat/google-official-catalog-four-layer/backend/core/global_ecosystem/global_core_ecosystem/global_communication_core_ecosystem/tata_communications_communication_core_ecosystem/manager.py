"""Read-only package manager for tata_communications; no network operations."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def load_provider() -> dict:
    return json.loads((ROOT / "provider.json").read_text(encoding="utf-8"))

def package_status() -> dict:
    data = load_provider()
    return {"provider_id": data["provider_id"], "package_type": data["package_type"], "live_connection_verified": False, "network_calls_enabled": False}

if __name__ == "__main__": print(json.dumps(package_status(), indent=2))
