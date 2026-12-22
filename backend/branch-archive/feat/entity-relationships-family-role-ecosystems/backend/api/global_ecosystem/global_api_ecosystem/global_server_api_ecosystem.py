"""Compatibility facade for the GLOBAL SERVER API ECOSYSTEM package."""

from pathlib import Path

__path__ = [str(Path(__file__).with_suffix(""))]

from .global_server_api_ecosystem.routes import router

ECOSYSTEM_NAME = "global_server_api_ecosystem"


def get_ecosystem_info() -> dict[str, str]:
    return {"name": ECOSYSTEM_NAME, "status": "router_available"}


__all__ = ["router", "ECOSYSTEM_NAME", "get_ecosystem_info"]
