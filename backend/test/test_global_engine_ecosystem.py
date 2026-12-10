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
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import (
        CATEGORIES, PROVIDER_ECOSYSTEMS, get_provider_catalog, get_catalog,
    )

    assert len(CATEGORIES) == 22
    provider_records = get_provider_catalog()
    # The filesystem is the source of truth: every executable engine.py must
    # appear exactly once, without a stale hard-coded provider count.
    from pathlib import Path
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root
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


def test_google_gemini_has_an_independent_engine_boundary_and_runtime_registration():
    from pathlib import Path
    from backend.engine.global_ecosystem.global_engine_ecosystem.global_ai_engine_ecosystem import (
        EcosystemEngineManager,
    )
    from backend.engine.global_ecosystem.global_engine_ecosystem.global_ai_engine_ecosystem.google_ai_engine_ecosystem import (
        PROVIDER_ID, ADAPTER_PROVIDER_ID, ProviderEngine,
    )
    import backend.engine.global_ecosystem.global_engine_ecosystem.global_ai_engine_ecosystem as ai_engine

    assert PROVIDER_ID == "google"
    assert ADAPTER_PROVIDER_ID == "google_gemini"
    package = Path(ai_engine.__file__).parent / "google_ai_engine_ecosystem"
    assert (package / "engine.py").is_file()
    assert ProviderEngine().health()["status"] == "NOT_CONFIGURED"

    manager = EcosystemEngineManager()
    assert "google_gemini" in manager.registry.list_ids()
    google_status = next(
        item for item in manager.provider_status()
        if item["provider_id"] == "google_gemini"
    )
    assert google_status["live_verified"] is False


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


def test_engine_root_exposes_independent_models_catalog_and_core_style_api():
    from backend.engine.global_ecosystem.global_engine_ecosystem import (
        ECOSYSTEM_ID, LAYER, EcosystemIdentity, get_catalog, get_category_catalog,
        get_provider_catalog, list_modules, get_module, tree,
    )
    from backend.engine.global_ecosystem.global_engine_ecosystem.models import EcosystemIdentity as Model
    from backend.engine.global_ecosystem.global_engine_ecosystem.catalog import ROOT_ID

    assert LAYER == "ENGINE"
    assert ECOSYSTEM_ID == ROOT_ID == "GLOBAL-ENGINE-ECOSYSTEM"
    assert EcosystemIdentity is Model
    assert len(get_catalog()) == 1 + len(get_category_catalog()) + len(get_provider_catalog())
    assert list_modules()["success"] is True
    assert get_module(ECOSYSTEM_ID)["success"] is True
    hierarchy = tree()
    assert hierarchy["success"] is True
    assert hierarchy["id"] == ECOSYSTEM_ID


def test_engine_identity_serialization_returns_detached_collections():
    from backend.engine.global_ecosystem.global_engine_ecosystem.models import EcosystemIdentity

    identity = EcosystemIdentity(
        ecosystem_id="ENGINE-TEST",
        name="ENGINE TEST",
        capabilities=["EXECUTE"],
        metadata={"owner": "ENGINE"},
    )
    serialized = identity.to_dict()
    serialized["capabilities"].append("MUTATED")
    serialized["metadata"]["owner"] = "MUTATED"
    assert identity.capabilities == ["EXECUTE"]
    assert identity.metadata == {"owner": "ENGINE"}
