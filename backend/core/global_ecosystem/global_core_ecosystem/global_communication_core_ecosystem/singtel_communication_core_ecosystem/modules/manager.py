"""Read-only module index for singtel."""
from pathlib import Path
MODULES = ["taxonomy","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
