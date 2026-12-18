"""Read-only module index for tata_communications."""
from pathlib import Path
MODULES = ["taxonomy","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
