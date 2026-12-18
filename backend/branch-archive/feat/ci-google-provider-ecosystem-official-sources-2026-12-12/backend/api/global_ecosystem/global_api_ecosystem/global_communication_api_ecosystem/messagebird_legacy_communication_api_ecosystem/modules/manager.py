"""Read-only module index for messagebird_legacy."""
from pathlib import Path
MODULES = ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def list_modules() -> list[str]: return list(MODULES)
