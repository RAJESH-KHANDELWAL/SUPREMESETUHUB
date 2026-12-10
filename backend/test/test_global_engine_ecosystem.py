"""Regression tests for the independent GLOBAL ENGINE ecosystem layer."""


def test_engine_catalog_mirrors_the_shared_category_taxonomy():
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import CATEGORIES
    from backend.engine.global_ecosystem.global_engine_ecosystem import LAYER

    assert LAYER == "ENGINE"
    expected = {
        "companies", "platforms", "server", "ai", "software_ai", "cloud",
        "security", "individual", "developer", "communication", "language",
        "video", "payment", "storage", "system", "hosting", "intimacy",
        "domain", "web", "social_media", "freelancer", "database",
    }
    actual = {
        item["ecosystem_id"].removeprefix("GLOBAL-").removesuffix("-ENGINE-ECOSYSTEM").lower().replace("-", "_")
        for item in CATEGORIES
    }
    assert actual == expected


def test_engine_packages_do_not_import_sibling_layers():
    import inspect
    import backend.engine.global_ecosystem.global_engine_ecosystem.manager as manager_module
    import backend.engine.global_ecosystem.global_engine_ecosystem.registry as registry_module

    source = "\n".join(inspect.getsource(module) for module in (
        manager_module, registry_module
    ))
    assert "backend.core.global_ecosystem" not in source
    assert "backend.api.global_ecosystem" not in source


def test_engine_catalog_includes_full_provider_hierarchy():
    from pathlib import Path
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import (
        CATEGORIES, PROVIDER_ECOSYSTEMS, get_provider_catalog, get_catalog,
    )

    assert len(CATEGORIES) == 22
    root = Path(engine_root.__file__).parent
    canonical_category_roots = {
        root / f"global_{name}_engine_ecosystem"
        for name in (
            "companies", "platforms", "server", "ai", "software_ai", "cloud",
            "security", "individual", "developer", "communication", "language",
            "video", "payment", "storage", "system", "hosting", "intimacy",
            "domain", "web", "social_media", "freelancer", "database",
        )
    }
    discovered_modules = {
        path.parent.relative_to(root).as_posix()
        for path in root.rglob("engine.py")
        if path.parent not in canonical_category_roots
    }
    provider_records = get_provider_catalog()
    catalog_modules = {
        item["module"].removeprefix("backend.engine.global_ecosystem.global_engine_ecosystem.").replace(".", "/")
        for item in provider_records
    }
    assert catalog_modules == discovered_modules
    assert len(PROVIDER_ECOSYSTEMS) == len(discovered_modules)
    assert all(item["ecosystem_type"] == "ENGINE_MODULE" for item in provider_records)
    assert len(get_catalog()) == 1 + len(CATEGORIES) + len(provider_records)
    category_ids = {item["ecosystem_id"] for item in CATEGORIES}
    module_prefix = "backend.engine.global_ecosystem.global_engine_ecosystem."
    assert all(
        item["ecosystem_id"] == item["module"].removeprefix(module_prefix)
        .replace(".", "/").upper().replace("/", "-").replace("_", "-")
        for item in provider_records
    )
    assert all(item["parent_id"] in category_ids for item in provider_records)



def test_all_engine_categories_have_independent_runtime_modules():
    from pathlib import Path
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root

    root = Path(engine_root.__file__).parent
    categories = (
        "companies", "platforms", "server", "ai", "software_ai", "cloud",
        "security", "individual", "developer", "communication", "language",
        "video", "payment", "storage", "system", "hosting", "intimacy",
        "domain", "web", "social_media", "freelancer", "database",
    )
    required = {"models.py", "catalog.py", "registry.py", "manager.py", "engine.py"}
    for category in categories:
        package = root / f"global_{category}_engine_ecosystem"
        assert required.issubset({item.name for item in package.iterdir()})


def test_provider_engine_packages_are_scaffolded_without_sibling_layer_imports():
    from pathlib import Path
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root

    root = Path(engine_root.__file__).parent
    assert (root / "global_ai_engine_ecosystem" / "openai_ai_engine_ecosystem" / "engine.py").exists()
    assert (root / "aws_engine_ecosystem" / "aws_lambda_engine_ecosystem" / "engine.py").exists()
    for path in root.rglob("*.py"):
        source = path.read_text(encoding="utf-8")
        assert "from backend.api." not in source
        assert "import backend.api." not in source
        assert "from backend.core." not in source
        assert "import backend.core." not in source
