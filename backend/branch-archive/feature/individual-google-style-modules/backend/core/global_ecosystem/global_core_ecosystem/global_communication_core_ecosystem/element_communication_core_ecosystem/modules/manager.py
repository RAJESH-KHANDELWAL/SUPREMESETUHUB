"""Read-only module index for element."""
from pathlib import Path
MODULES = ["taxonomy","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
