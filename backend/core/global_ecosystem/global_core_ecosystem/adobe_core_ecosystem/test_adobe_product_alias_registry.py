from pathlib import Path
import sys

CORE_ROOT = Path(__file__).resolve().parent
CORE_PACKAGE_ROOT = CORE_ROOT.parents[1]
sys.path.insert(0, str(CORE_PACKAGE_ROOT))

from global_core_ecosystem.adobe_core_ecosystem.product_alias_registry import (
    get_product_alias,
    load_product_alias_registry,
    validate_product_alias_registry,
)


def test_alias_registry_contains_exactly_19_consolidated_aliases():
    registry = load_product_alias_registry()
    assert registry["alias_count"] == 19
    assert len(registry["aliases"]) == 19
    assert validate_product_alias_registry() == []


def test_each_alias_has_an_existing_canonical_target_directory():
    registry = load_product_alias_registry()
    for record in registry["aliases"]:
        for target in record["canonical_target_directories"]:
            assert (CORE_ROOT / target).is_dir(), (record["alias_directory"], target)


def test_elements_2027_product_is_not_confused_with_its_bundle_alias():
    assert (CORE_ROOT / "adobe_photoshop_elements_2027_core_ecosystem").is_dir()
    bundle = get_product_alias(
        "adobe_photoshop_elements_and_premiere_elements_2027_core_ecosystem"
    )
    assert bundle is not None
    assert set(bundle["canonical_target_directories"]) == {
        "adobe_photoshop_elements_2027_core_ecosystem",
        "adobe_premiere_elements_2027_core_ecosystem",
    }
