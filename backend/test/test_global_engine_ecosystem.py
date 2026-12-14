"""Regression tests for the independent GLOBAL ENGINE ecosystem layer."""

def test_engine_catalog_discovers_its_own_category_taxonomy():
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import (
        CATEGORIES, ROOT_ID, get_category_catalog,
    )
    from backend.engine.global_ecosystem.global_engine_ecosystem import LAYER

    assert LAYER == "ENGINE"
    categories = get_category_catalog()
    assert categories
    assert CATEGORIES == categories
    assert all(item["ecosystem_type"] == "ENGINE_CATEGORY" for item in categories)
    assert all(item["parent_id"] == ROOT_ID for item in categories)
    assert all(item["ecosystem_id"].endswith("-ENGINE-ECOSYSTEM") for item in categories)


def test_engine_registry_boundary_does_not_import_sibling_core_or_api():
    import inspect
    import backend.engine.global_ecosystem.global_engine_ecosystem.manager as manager_module
    import backend.engine.global_ecosystem.global_engine_ecosystem.registry as registry_module

    source = "\n".join(inspect.getsource(module) for module in (
        manager_module, registry_module
    ))
    assert "backend.core.global_ecosystem" not in source
    assert "backend.api.global_ecosystem" not in source


def test_engine_catalog_has_a_valid_discovered_parent_hierarchy():
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import (
        CATEGORIES, PROVIDER_ECOSYSTEMS, ROOT_ID, get_provider_catalog, get_catalog,
    )

    categories = CATEGORIES
    providers = get_provider_catalog()
    category_ids = {item["ecosystem_id"] for item in categories}
    assert providers == PROVIDER_ECOSYSTEMS
    assert len({item["ecosystem_id"] for item in categories}) == len(categories)
    assert len({item["ecosystem_id"] for item in providers}) == len(providers)
    assert not ({item["ecosystem_id"] for item in categories} & {item["ecosystem_id"] for item in providers})
    assert all(item["ecosystem_type"] == "ENGINE_MODULE" for item in providers)
    assert all(item["parent_id"] in category_ids for item in providers)
    catalog = get_catalog()
    assert catalog[0]["ecosystem_id"] == ROOT_ID
    assert len(catalog) == 1 + len(categories) + len(providers)


def test_every_discovered_engine_category_has_a_matching_package():
    from pathlib import Path
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import CATEGORIES
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root

    root = Path(engine_root.__file__).parent
    for category in CATEGORIES:
        slug = category["ecosystem_id"].removesuffix("-ENGINE-ECOSYSTEM").lower().replace("-", "_")
        package = root / f"global_{slug}_engine_ecosystem"
        assert package.is_dir(), f"Missing ENGINE category package: {package}"
        if category["module_count"]:
            assert any(package.rglob("engine.py")), f"No engine.py discovered in {package}"


def test_google_and_aws_provider_engine_packages_are_scaffolded():
    from pathlib import Path
    import backend.engine.global_ecosystem.global_engine_ecosystem as engine_root

    root = Path(engine_root.__file__).parent
    assert (root / "global_ai_engine_ecosystem" / "openai_ai_engine_ecosystem" / "engine.py").is_file()
    assert (root / "aws_engine_ecosystem" / "aws_lambda_engine_ecosystem" / "engine.py").is_file()


def test_engine_category_taxonomy_keeps_provider_roots_under_platforms():
    from backend.engine.global_ecosystem.global_engine_ecosystem.manager import (
        CATEGORIES, PROVIDER_ECOSYSTEMS,
    )

    category_ids = {item["ecosystem_id"] for item in CATEGORIES}
    provider_ids = {item["ecosystem_id"] for item in PROVIDER_ECOSYSTEMS}

    # Provider-specific roots are modules under the canonical platform category,
    # not additional top-level ENGINE categories.
    if "PLATFORMS-ENGINE-ECOSYSTEM" in category_ids:
        assert "AWS-ENGINE-ECOSYSTEM" not in category_ids
        aws_modules = [item for item in PROVIDER_ECOSYSTEMS if "AWS-ENGINE-ECOSYSTEM" in item["ecosystem_id"]]
        assert all(item["parent_id"] == "PLATFORMS-ENGINE-ECOSYSTEM" for item in aws_modules)
    assert category_ids.isdisjoint(provider_ids)
    assert all(item["parent_id"] in category_ids for item in PROVIDER_ECOSYSTEMS)
