"""Structural regression checks for the independent ENGINE provider hierarchy."""
from pathlib import Path
import re


BACKEND = Path(__file__).resolve().parents[1]
ENGINE_ROOT = BACKEND / "engine" / "global_ecosystem" / "global_engine_ecosystem"

CANONICAL_CATEGORIES = (
    "companies", "platforms", "server", "ai", "software_ai", "cloud",
    "security", "individual", "developer", "communication", "language",
    "video", "payment", "storage", "system", "hosting", "intimacy",
    "domain", "web", "social_media", "freelancer", "database",
)
CATEGORY_ROOTS = {
    ENGINE_ROOT / f"global_{name}_engine_ecosystem"
    for name in CANONICAL_CATEGORIES
}

KAMASUTRA_ENGINE_ROOT = (
    "global_kamasutra_relationship_intimacy_sex_chudai_porn_adult_health_wellness_engine_ecosystem"
)


def _module_path(record: dict) -> str:
    prefix = "backend.engine.global_ecosystem.global_engine_ecosystem."
    return record["module"].removeprefix(prefix).replace(".", "/")


def test_engine_catalog_covers_every_executable_provider_module_once():
    from backend.engine.global_ecosystem.global_engine_ecosystem.catalog import (
        CATEGORIES, PROVIDER_ECOSYSTEMS, get_catalog, get_provider_catalog,
    )

    assert len(CATEGORIES) == len(CANONICAL_CATEGORIES) == 22
    discovered = {
        path.parent.relative_to(ENGINE_ROOT).as_posix()
        for path in ENGINE_ROOT.rglob("engine.py")
        if path.parent not in CATEGORY_ROOTS
    }
    records = get_provider_catalog()
    catalogued = {_module_path(record) for record in records}

    assert discovered, "ENGINE must expose executable provider modules"
    assert catalogued == discovered, "ENGINE catalog must exactly match discovered provider modules"
    assert len(records) == len(discovered)
    assert len(PROVIDER_ECOSYSTEMS) == len(discovered)
    assert len(get_catalog()) == 1 + len(CATEGORIES) + len(records)
    assert all(record["ecosystem_type"] == "ENGINE_MODULE" for record in records)
    category_ids = {record["ecosystem_id"] for record in CATEGORIES}
    assert all(record["parent_id"] in category_ids for record in records)


def test_every_provider_module_has_importable_package_initializers():
    provider_modules = [
        path.parent for path in ENGINE_ROOT.rglob("engine.py")
        if path.parent not in CATEGORY_ROOTS
    ]
    assert provider_modules, "ENGINE provider module inventory must not be empty"
    for module_dir in provider_modules:
        current = module_dir
        while current != ENGINE_ROOT:
            assert (current / "__init__.py").is_file(), (
                f"Missing package initializer for ENGINE module: {current}"
            )
            current = current.parent


def test_all_canonical_engine_categories_have_independent_runtime_modules():
    required = {"__init__.py", "models.py", "catalog.py", "registry.py", "manager.py", "engine.py"}
    for category_root in sorted(CATEGORY_ROOTS):
        assert category_root.is_dir(), f"Missing canonical ENGINE category: {category_root}"
        present = {item.name for item in category_root.iterdir() if item.is_file()}
        assert required.issubset(present), (
            f"Canonical ENGINE category is missing files: {category_root}: {sorted(required - present)}"
        )


def test_kamasutra_manager_loads_and_registers_all_62_existing_child_engines():
    from backend.engine.global_ecosystem.global_engine_ecosystem.global_kamasutra_relationship_intimacy_sex_chudai_porn_adult_health_wellness_engine_ecosystem import (
        CHILD_ENGINE_MODULES,
        EcosystemEngineManager,
    )

    manager = EcosystemEngineManager()
    status = manager.status()
    assert len(CHILD_ENGINE_MODULES) == 62
    assert status["loaded_child_engine_count"] == 62
    assert status["registered_count"] == 62
    assert status["load_error_count"] == 0
    assert status["status"] == "NOT_CONFIGURED"


def test_kamasutra_manager_configures_and_executes_a_registered_child_engine():
    from backend.engine.global_ecosystem.global_engine_ecosystem.global_kamasutra_relationship_intimacy_sex_chudai_porn_adult_health_wellness_engine_ecosystem import (
        CHILD_ENGINE_MODULES,
        EcosystemEngineManager,
    )

    manager = EcosystemEngineManager()
    child_id = CHILD_ENGINE_MODULES[0]
    manager.configure_child(child_id, lambda operation, payload: {
        "operation": operation,
        "payload": payload,
    })
    result = manager.execute(child_id, "self-test", {"ok": True})
    assert result == {"operation": "self-test", "payload": {"ok": True}}
    assert manager.status()["configured_child_engine_count"] == 1
    assert manager.status()["status"] == "PARTIALLY_CONFIGURED"


def test_engine_ecosystem_source_has_no_api_or_core_imports():
    pattern = re.compile(r"^\\s*(?:from|import)\\s+backend\\.(?:api|core)(?:\\.|\\s|$)", re.MULTILINE)
    for source in (BACKEND / "engine" / "global_ecosystem").rglob("*.py"):
        if pattern.search(source.read_text(encoding="utf-8")):
            raise AssertionError(f"Cross-layer import found in {source}")
