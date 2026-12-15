"""Read-only module index for tencent_cloud."""
from pathlib import Path
MODULES = ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def list_modules() -> list[str]: return list(MODULES)
