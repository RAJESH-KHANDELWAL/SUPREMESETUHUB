"""Module inventory for Google Play APP CORE."""
MODULES=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
def list_modules(): return [{"module_id":m,"status":"CATALOG_DEFINED"} for m in MODULES]
