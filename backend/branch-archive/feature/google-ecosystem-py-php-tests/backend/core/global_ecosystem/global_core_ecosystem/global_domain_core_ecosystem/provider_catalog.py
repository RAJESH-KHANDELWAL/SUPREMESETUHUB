"""Canonical read-only CORE provider registry facade."""
import json
from pathlib import Path
def load_registry(): return json.loads((Path(__file__).with_name("provider_directory_registry.json")).read_text(encoding="utf-8"))
def list_providers(): return list(load_registry()["providers"])
def get_provider(provider_id): return next((p for p in list_providers() if p["provider_id"]==provider_id),None)
