"""SUPREMESETUHUB central WordPress hub manifest."""
from __future__ import annotations

HUB_NAME = "SUPREMESETUHUB"
HUB_LABEL = "👑 SUPREMESETUHUB 👑"
HUB_BRAND = "👑 DR RAJESH KHANDELWAL IBC 👑"
WORDPRESS_ENTRYPOINT = "supreme_setu_hub.php"
WORDPRESS_MENU = {
    "type": "top_level",
    "slug": "supremesetuhub",
    "label": HUB_LABEL,
    "capability": "manage_options",
    "icon": "custom-crown-svg-base64",
    "version": "1.3.4",
    "integrated_connector": "supreme_setu_hub.php",
    "legacy_standalone_connector": False,
    "dashboard_slug": "supremesetuhub-dashboard",
    "dashboard_label": "👑 Dashboard 👑",
    "connector_menu_slug": "supremesetuhub-api-catalog",
    "connector_menu_label": "API & Catalog",
}
COMPANION_PLUGIN = {
    "name": "DR RAJESH KHANDELWAL IBC",
    "entrypoint": "dr-rajesh-khandelwal-ibc.php",
    "menu_slug": "dr-rajesh-khandelwal-ibc-dashboard",
}
PLUGINS = {
    "supreme": "SUPREME by SUPREMESETUHUB",
    "supreme_ecosystem": "SUPREME ECOSYSTEM by SUPREMESETUHUB",
}


def hub_manifest() -> dict:
    return {
        "hub": HUB_NAME,
        "label": HUB_LABEL,
        "brand": HUB_BRAND,
        "wordpress_entrypoint": WORDPRESS_ENTRYPOINT,
        "wordpress_menu": WORDPRESS_MENU,
        "companion_plugin": COMPANION_PLUGIN,
        "plugins": PLUGINS,
    }


"""Python companion manifest for the SUPREMESETUHUB WordPress connector.

WordPress executes the PHP connector. This module is intended for the Python
backend and does not run inside WordPress.
"""
HUB_NAME = "SUPREMESETUHUB"
CONNECTOR_NAME = "WordPress"
STATUS_ENDPOINT = "/wp-json/supremesetuhub/v1/connector-status"

def connector_manifest() -> dict:
    return {
        "hub": HUB_NAME,
        "connector": CONNECTOR_NAME,
        "php_runtime_file": "supreme_setu_hub.php",
        "status_endpoint": STATUS_ENDPOINT,
        "wordpress_runtime": "PHP",
    }
