"""Module inventory for Huawei AppGallery APP API."""
MODULES=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def list_modules(): return [{"module_id":m,"status":"NOT_CONFIGURED"} for m in MODULES]
