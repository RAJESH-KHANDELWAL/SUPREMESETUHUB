"""Read-only module index for valkey."""
MODULES = ["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
