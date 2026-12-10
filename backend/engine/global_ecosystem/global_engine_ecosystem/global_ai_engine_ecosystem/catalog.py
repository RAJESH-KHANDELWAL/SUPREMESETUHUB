"""Compatibility catalog facade for GLOBAL AI ENGINE ECOSYSTEM.

The provider descriptors remain owned by manager.py to preserve its existing
public catalogue contract while exposing a dedicated catalog module.
"""
from .manager import CATALOG, list_engines

__all__ = ["CATALOG", "list_engines"]
