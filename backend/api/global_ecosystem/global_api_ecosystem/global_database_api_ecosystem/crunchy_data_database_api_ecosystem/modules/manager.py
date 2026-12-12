"""Read-only module index for crunchy_data."""
MODULES = ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def list_modules() -> list[str]: return list(MODULES)
