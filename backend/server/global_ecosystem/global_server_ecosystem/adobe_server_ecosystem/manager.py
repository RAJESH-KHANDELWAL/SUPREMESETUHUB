"""Resolve documented HTTP methods and paths for offline server integration planning."""

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager


def routes(folder):
    for family in get_manager().list_families():
        if family["folder"] == folder:
            return tuple((item["method"], item["path"]) for item in family.get("endpoint_catalog", [])
                         if item.get("method") and item.get("path"))
    raise KeyError(folder)
