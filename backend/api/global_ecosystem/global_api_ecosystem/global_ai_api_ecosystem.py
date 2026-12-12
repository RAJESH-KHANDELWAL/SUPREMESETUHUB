"""Compatibility facade for the GLOBAL AI API ECOSYSTEM package."""

from pathlib import Path

__path__ = [str(Path(__file__).with_suffix(""))]

from .global_ai_api_ecosystem.routes import router

__all__ = ["router"]
