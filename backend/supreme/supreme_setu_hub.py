"""SUPREME backend module for SUPREME SETU HUB."""
from .supreme_setu_hub.identity import IDENTITY
MODULE_NAME = "SUPREME SETU HUB"
def module_manifest() -> dict:
    return {"module": MODULE_NAME, "identity": dict(IDENTITY)}
__all__ = ["MODULE_NAME", "IDENTITY", "module_manifest"]
