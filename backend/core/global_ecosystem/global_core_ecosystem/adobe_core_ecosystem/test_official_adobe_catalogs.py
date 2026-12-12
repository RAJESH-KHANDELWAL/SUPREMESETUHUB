from pathlib import Path
import sys

CORE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = CORE_ROOT.parents[4]
API_ROOT = REPO_ROOT / "backend" / "api" / "global_ecosystem" / "global_api_ecosystem" / "adobe_api_ecosystem"
sys.path.insert(0, str(CORE_ROOT))
sys.path.insert(0, str(API_ROOT))

from official_product_catalog import PRODUCT_NAMES, get_catalog as get_product_catalog
from official_api_reference_catalog import API_NAMES, get_catalog as get_api_catalog


def _slug(name: str) -> str:
    import re
    value = name.lower().replace("&", " and ")
    value = re.sub(r"\\([^)]*\\)", " ", value)
    value = re.sub(r"[^a-z0-9]+", "_", value).strip("_")
    return re.sub(r"^adobe_", "", value)


def test_official_product_catalog_is_unique_and_source_backed():
    assert len(PRODUCT_NAMES) == 100
    assert len(set(PRODUCT_NAMES)) == len(PRODUCT_NAMES)
    assert all(item["source_url"] == "https://www.adobe.com/products/catalog.html" for item in get_product_catalog())


def test_experience_platform_api_reference_catalog_is_unique():
    assert len(API_NAMES) == 26
    assert len(set(API_NAMES)) == len(API_NAMES)
    assert all(item["api_status"] == "OFFICIAL_REFERENCE_LISTED" for item in get_api_catalog())
    assert all(item["live_connection_verified"] is False for item in get_api_catalog())


def test_each_official_product_has_core_and_api_manager_files():
    for name in PRODUCT_NAMES:
        slug = _slug(name)
        core = CORE_ROOT / f"adobe_{slug}_core_ecosystem"
        api = API_ROOT / f"adobe_{slug}_api_ecosystem"
        assert (core / "manager.py").is_file(), f"Missing Core Python manager: {name}"
        assert (core / "manager.php").is_file(), f"Missing Core PHP manager: {name}"
        assert (api / "manager.py").is_file(), f"Missing API Python manager: {name}"
        assert (api / "manager.php").is_file(), f"Missing API PHP manager: {name}"
