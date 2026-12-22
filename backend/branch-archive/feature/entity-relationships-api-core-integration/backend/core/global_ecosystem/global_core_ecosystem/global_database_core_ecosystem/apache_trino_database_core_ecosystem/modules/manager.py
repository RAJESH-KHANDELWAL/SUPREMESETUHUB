"""Read-only module index for apache_trino."""
MODULES = ["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules() -> list[str]: return list(MODULES)
