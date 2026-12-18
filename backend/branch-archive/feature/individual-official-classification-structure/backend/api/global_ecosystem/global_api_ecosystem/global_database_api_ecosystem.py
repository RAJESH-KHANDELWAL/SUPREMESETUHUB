"""Compatibility facade for the GLOBAL DATABASE API ECOSYSTEM package."""

from pathlib import Path

__path__ = [str(Path(__file__).with_suffix(""))]

from .global_database_api_ecosystem.routes import router

__all__ = ["router"]
