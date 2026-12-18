"""Read-only ENGINE metadata manager for Firebase Performance Monitoring."""
from __future__ import annotations
import json
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog_scope.json")

def load_catalog() -> dict:
    return json.loads(CATALOG.read_text(encoding="utf-8"))

if __name__ == "__main__":
    data = load_catalog()
    print(f"{data['product']['name']}: {data['mapping_status']}")
