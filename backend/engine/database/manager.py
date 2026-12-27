"""Compatibility import for the relocated backend database engine.

The DatabaseEngine implementation now lives in backend.database.engine.
"""

from backend.database.engine import DatabaseEngine

__all__ = ["DatabaseEngine"]
