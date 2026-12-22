"""Canonical paths, ownership, and file contracts for Infrastructure."""
INFRASTRUCTURE_MODULES = (
    "backup", "billing", "content_delivery_network", "containers", "database", "domain_name_system", "domains",
    "email", "firewall", "file_transfer_protocol", "hosting", "ip_address_management", "load_balancer", "model",
    "monitoring", "network", "object_storage", "security", "server", "transport_layer_security", "storage",
)
# Platform and continuity ecosystems have their own ecosystem packages; they are
# not counted as the 21 Infrastructure service domains above.
INFRASTRUCTURE_ECOSYSTEM_DOMAINS = (
    "android", "ios", "backup", "rebackup", "recovery", "rerecovery",
    "database", "redatabase", "history", "rehistory", "operating_system", "storage",
    "restorage", "sync", "resync",
)
DOMAIN_REQUIRED_FILES = {
    "database": ("__init__.py", "controller.py", "model.py", "service.py", "healthcheck.py"),
    "file_transfer_protocol": ("__init__.py", "controller.py", "model.py", "service.py", "healthcheck.py", "profiles.py"),
    "model": ("__init__.py", "README.md", "resource.py"),
}
DEFAULT_DOMAIN_REQUIRED_FILES = ("__init__.py", "controller.py", "model.py", "service.py")
INFRASTRUCTURE_ROOT_MODULES = ("controller", "hostinger_catalog", "repository", "service")
PROVIDER_ADAPTER_PATHS = {
    "hostinger_api": "backend.global_ecosystem.global_hosting_ecosystem.hostinger_api",
    "nsfwinfra": "backend.global_ecosystem.nsfwinfra_ecosystem.nsfwinfra",
}
ECOSYSTEM_ROOT = "backend.infrastructure.global_ecosystem.global_infrastructure_ecosystem"
ECOSYSTEM_DOMAIN_PATHS = {name: f"{ECOSYSTEM_ROOT}.{name}" for name in INFRASTRUCTURE_MODULES}
CANONICAL_DOMAIN_PATHS = dict(ECOSYSTEM_DOMAIN_PATHS)
CANONICAL_ECOSYSTEM_DOMAIN_PATHS = {
    name: f"{ECOSYSTEM_ROOT}.{name}.global_ecosystem.global_{name}_ecosystem"
    for name in INFRASTRUCTURE_ECOSYSTEM_DOMAINS
}
ROOT_MODULE_ADAPTER_PATH = f"{ECOSYSTEM_ROOT}.modules"
CANONICAL_ROOT_MODULE_PATHS = {
    name: f"{ROOT_MODULE_ADAPTER_PATH}.{name}"
    for name in INFRASTRUCTURE_ROOT_MODULES
    if name in {"controller", "repository", "service", "hostinger_catalog"}
}
INTEGRATION_PATHS = {
    "core": f"{ECOSYSTEM_ROOT}.integrations.core",
    "global_core_ecosystem": f"{ECOSYSTEM_ROOT}.integrations.global_core_ecosystem",
    "global_infrastructure_core_ecosystem": "backend.core.global_ecosystem.global_core_ecosystem.global_infrastructure_core_ecosystem",
}


def get_module_paths() -> dict[str, str]:
    return dict(CANONICAL_DOMAIN_PATHS)


def get_ecosystem_domain_paths() -> dict[str, str]:
    return dict(ECOSYSTEM_DOMAIN_PATHS)


def get_canonical_ecosystem_domain_paths() -> dict[str, str]:
    return dict(CANONICAL_ECOSYSTEM_DOMAIN_PATHS)


def get_root_module_paths() -> dict[str, str]:
    paths = {
        name: f"{ECOSYSTEM_ROOT}.modules.{name}"
        for name in ("controller", "repository", "service", "hostinger_catalog")
    }
    paths.update(PROVIDER_ADAPTER_PATHS)
    return paths


def get_canonical_ownership() -> dict[str, str]:
    return {
        "infrastructure_control_plane": ECOSYSTEM_ROOT,
        "infrastructure_global_hub": ECOSYSTEM_ROOT,
        "infrastructure_domain_sources": f"{ECOSYSTEM_ROOT}/<domain>",
        "infrastructure_domain_adapters": f"{ECOSYSTEM_ROOT}/<domain>",
        "infrastructure_root_module_adapters": ROOT_MODULE_ADAPTER_PATH,
        "infrastructure_ecosystem_domains": f"{ECOSYSTEM_ROOT}/<domain>/global_ecosystem/global_<domain>_ecosystem",
        "core_foundation": "backend.core",
        "core_global_ecosystem_facade": "backend.core.global_ecosystem",
        "global_core_ecosystem": "backend.core.global_ecosystem.global_core_ecosystem",
        "global_infrastructure_core_ecosystem": INTEGRATION_PATHS["global_infrastructure_core_ecosystem"],
        "core_integration_adapter": INTEGRATION_PATHS["core"],
        "global_core_integration_adapter": INTEGRATION_PATHS["global_core_ecosystem"],
        "global_ecosystem_root": "backend.global_ecosystem",
        "server_ecosystem": "backend.server.global_ecosystem.global_server_ecosystem",
        "database_persistence": "backend.database",
        "storage_implementation": "backend.storage",
        "http_orchestration": "backend.api",
        "provider_execution": "backend.engine",
    }
