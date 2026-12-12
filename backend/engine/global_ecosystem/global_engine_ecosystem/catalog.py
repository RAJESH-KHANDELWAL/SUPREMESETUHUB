"""Root catalog and filesystem discovery for the independent ENGINE layer."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

ROOT_ID = "GLOBAL-ENGINE-ECOSYSTEM"
ROOT: dict[str, Any] = {
    "ecosystem_id": ROOT_ID,
    "name": "GLOBAL ENGINE ECOSYSTEM",
    "ecosystem_type": "ENGINE_LAYER",
    "status": "REGISTERED",
    "enabled": True,
    "capabilities": ["EXECUTION", "PROCESSING", "ORCHESTRATION"],
    "parent_id": None,
    "metadata": {"owner_layer": "ENGINE"},
}

_PACKAGE_ROOT = Path(__file__).resolve().parent

# These are the repository's canonical ENGINE domains. Provider namespaces
# are children of a domain, not additional domains of their own.
_CANONICAL_CATEGORIES = (
    "companies", "platforms", "server", "ai", "software_ai", "cloud",
    "security", "individual", "developer", "communication", "language",
    "video", "payment", "storage", "system", "hosting", "intimacy",
    "domain", "web", "social_media", "freelancer", "database",
)
_CATEGORY_IDS = {
    name: f"GLOBAL-{name.upper().replace('_', '-')}-ENGINE-ECOSYSTEM"
    for name in _CANONICAL_CATEGORIES
}

# Explicitly route legacy and specialist root namespaces into the canonical
# taxonomy. Vendor-owned root namespaces (for example adobe_engine_ecosystem)
# are classified under platforms.
_NAMESPACE_CATEGORY = {
    "adult_relationships": "intimacy",
    "app": "platforms",
    "bada_business": "companies",
    "cloudflare": "cloud",
    "company_companies": "companies",
    "core": "system",
    "entity_relationships": "companies",
    "infrastructure": "system",
    "integrations": "platforms",
    "kamasutra_relationship_intimacy_sex_chudai_porn_adult_health_wellness": "intimacy",
    "organizations": "companies",
    "people_life": "individual",
    "programming_language": "developer",
    "software": "software_ai",
    "tools": "developer",
    "vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture": "domain",
    "vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_service_work_business": "companies",
    "vps": "hosting",
    "web": "web",
    "website": "web",
    "cultural_knowledge": "domain",
}


def _category_for_namespace(directory: Path) -> str:
    name = directory.name.removesuffix("_engine_ecosystem")
    if name.startswith("global_"):
        name = name.removeprefix("global_")
    if name in _CATEGORY_IDS:
        return name
    if name in _NAMESPACE_CATEGORY:
        return _NAMESPACE_CATEGORY[name]
    # Top-level vendor ecosystems are platform providers unless a namespace
    # explicitly declares a more specific canonical domain above.
    return "platforms"


def _discover() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Discover 22 canonical categories and every executable provider module."""
    category_dirs = {
        category: _PACKAGE_ROOT / f"global_{category}_engine_ecosystem"
        for category in _CANONICAL_CATEGORIES
    }
    missing = [name for name, path in category_dirs.items() if not path.is_dir()]
    if missing:
        raise FileNotFoundError(
            "Missing canonical ENGINE category packages: " + ", ".join(missing)
        )

    categories = [
        {
            "ecosystem_id": _CATEGORY_IDS[name],
            "name": f"GLOBAL {name.replace('_', ' ').upper()} ENGINE ECOSYSTEM",
            "ecosystem_type": "ENGINE_CATEGORY",
            "parent_id": ROOT_ID,
            "module_count": sum(1 for _ in category_dirs[name].rglob("engine.py")),
            "status": "DISCOVERED" if any(category_dirs[name].rglob("engine.py")) else "CATALOG_ONLY",
            "capabilities": ["ENGINE_MODULE_DISCOVERY"],
        }
        for name in _CANONICAL_CATEGORIES
    ]

    providers: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for directory in sorted(_PACKAGE_ROOT.iterdir(), key=lambda item: item.name):
        if not directory.is_dir() or directory.name.startswith("_"):
            continue
        if not directory.name.endswith("_engine_ecosystem"):
            continue
        category = _category_for_namespace(directory)
        parent_id = _CATEGORY_IDS[category]
        for module in sorted(directory.rglob("engine.py"), key=lambda item: item.as_posix()):
            # The canonical category's own engine.py is its category runtime,
            # not a child provider. Registering it as a child would create a
            # self-parent relationship in the hierarchy.
            if (
                module.parent == directory
                and directory.name == f"global_{category}_engine_ecosystem"
            ):
                continue
            relative = module.parent.relative_to(_PACKAGE_ROOT).as_posix()
            module_id = relative.upper().replace("/", "-").replace("_", "-")
            if module_id in seen_ids:
                raise ValueError(f"Duplicate ENGINE provider identity: {module_id}")
            seen_ids.add(module_id)
            providers.append({
                "ecosystem_id": module_id,
                "name": relative.replace("/", " ").replace("_", " ").upper(),
                "ecosystem_type": "ENGINE_MODULE",
                "parent_id": parent_id,
                "module": f"{__package__}." + relative.replace("/", "."),
                "entrypoint": "engine.py",
                "status": "DISCOVERED",
                "capabilities": ["ENGINE_EXECUTION_MODULE"],
            })
    return categories, providers


def get_catalog() -> list[dict[str, Any]]:
    """Return detached root, category, and provider catalog records."""
    categories, providers = _discover()
    return [deepcopy(ROOT), *deepcopy(categories), *deepcopy(providers)]


def get_category_catalog() -> list[dict[str, Any]]:
    categories, _ = _discover()
    return deepcopy(categories)


def get_provider_catalog() -> list[dict[str, Any]]:
    _, providers = _discover()
    return deepcopy(providers)


CATEGORIES, PROVIDER_ECOSYSTEMS = _discover()

__all__ = [
    "ROOT_ID", "ROOT", "CATEGORIES", "PROVIDER_ECOSYSTEMS",
    "get_catalog", "get_category_catalog", "get_provider_catalog",
]
