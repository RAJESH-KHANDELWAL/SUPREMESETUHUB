"""Backend manifest for SUPREME CONTROL PANEL ECOSYSTEM."""
MODULE_NAME = "SUPREME CONTROL PANEL ECOSYSTEM"
PARENT_MODULE = "SUPREME ECOSYSTEM"
PARENT_BRAND = "DR RAJESH KHANDELWAL IBC"
WORDPRESS_ENTRYPOINT = "supreme_control_panel_ecosystem.php"
WORDPRESS_MENU_SLUG = "supreme-control-panel-ecosystem"
CAPABILITY = "manage_options"

def module_manifest() -> dict:
    return {
        "module": MODULE_NAME,
        "parent_module": PARENT_MODULE,
        "parent_brand": PARENT_BRAND,
        "wordpress_entrypoint": WORDPRESS_ENTRYPOINT,
        "wordpress_menu_slug": WORDPRESS_MENU_SLUG,
        "capability": CAPABILITY,
        "connection": "shared_control_plane",
    }
