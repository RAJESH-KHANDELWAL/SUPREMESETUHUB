import json
from pathlib import Path

def registry() -> dict:
    return json.loads(Path(__file__).with_name('platform_registry.json').read_text(encoding='utf-8'))
