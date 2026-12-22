"""SUPREME backend entry point for KHANDELWAL GROUP AND COMPANIES."""
from .khandelwal_group_and_companies.identity import IDENTITY
MODULE_NAME = "KHANDELWAL GROUP AND COMPANIES"
def module_manifest() -> dict:
    return {"module": MODULE_NAME, "identity": dict(IDENTITY)}
__all__ = ["MODULE_NAME", "IDENTITY", "module_manifest"]
