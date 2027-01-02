"""Local ecosystem configuration loader."""
import json
from pathlib import Path

def load_configuration() -> dict:
    return json.loads(Path(__file__).with_name("ecosystem.json").read_text(encoding="utf-8"))
