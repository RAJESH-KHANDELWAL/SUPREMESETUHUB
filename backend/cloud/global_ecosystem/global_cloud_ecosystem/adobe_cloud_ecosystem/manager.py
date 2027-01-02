"""List Creative Cloud Assets operations documented in the Adobe API catalog."""

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager


def asset_operations():
    assets = next(item for item in get_manager().list_families()
                  if item["folder"] == "adobe_creative_cloud_assets_api_ecosystem")
    return tuple(dict(entry) for entry in assets["endpoint_catalog"])
