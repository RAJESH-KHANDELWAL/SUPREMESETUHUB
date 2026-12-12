"""Compatibility facade for the GLOBAL CLOUD API ECOSYSTEM package."""

from pathlib import Path

__path__ = [str(Path(__file__).with_suffix(""))]

from .global_cloud_api_ecosystem.routes import router

__all__ = ["router"]
