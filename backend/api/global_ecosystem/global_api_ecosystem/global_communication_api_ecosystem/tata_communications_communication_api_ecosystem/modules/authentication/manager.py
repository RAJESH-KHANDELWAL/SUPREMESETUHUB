"""Read-only API authentication package manager for tata_communications.
No network calls, credentials, or live provider operations are performed.
"""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def load_metadata() -> dict:
    return json.loads((ROOT / "module.json").read_text(encoding="utf-8"))

def status() -> dict:
    data = load_metadata()
    return {"provider_id": data["provider_id"], "module": data["module_id"], "status": data["implementation_status"], "network_enabled": False}

if __name__ == "__main__": print(json.dumps(status(), indent=2))
