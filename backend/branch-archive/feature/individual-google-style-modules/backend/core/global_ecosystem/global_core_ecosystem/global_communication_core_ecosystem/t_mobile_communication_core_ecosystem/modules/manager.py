"""Read-only module index for t_mobile."""
from pathlib import Path
MODULES = ["taxonomy","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
