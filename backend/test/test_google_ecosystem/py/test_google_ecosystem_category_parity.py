"""Category-by-category parity checks for the 13 Google CI ecosystems."""
from pathlib import Path

import pytest

GOOGLE_CATEGORIES = (
    "api",
    "cloud",
    "config",
    "core",
    "database",
    "dns",
    "engine",
    "integration",
    "model",
    "monitoring",
    "provider",
    "server",
    "storage",
)

REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
ROOT_CI = (
    REPOSITORY_ROOT
    / "continuous_integration"
    / "global_ecosystem"
    / "global_continuous_integration_ecosystem"
    / "ci_google_ecosystem"
)
BACKEND_CI = (
    REPOSITORY_ROOT
    / "backend"
    / "continuous_integration"
    / "global_ecosystem"
    / "global_continuous_integration_ecosystem"
    / "ci_google_ecosystem"
)


@pytest.mark.parametrize("category", GOOGLE_CATEGORIES)
def test_google_ci_category_has_python_and_php_entrypoints_at_both_levels(category):
    """Every Google CI category must have matching root and backend language runners."""
    folder = f"ci_google_{category}_ecosystem"
    for ci_root in (ROOT_CI, BACKEND_CI):
        category_dir = ci_root / folder
        assert category_dir.is_dir(), f"Missing Google CI category: {category_dir}"
        assert (category_dir / f"{folder}.py").is_file(), (
            f"Missing Python CI entry point: {category_dir / f'{folder}.py'}"
        )
        assert (category_dir / f"{folder}.php").is_file(), (
            f"Missing PHP CI entry point: {category_dir / f'{folder}.php'}"
        )


def test_google_ci_category_inventory_is_exactly_thirteen():
    """The canonical Google CI inventory must stay aligned with the 13 named categories."""
    expected = {f"ci_google_{category}_ecosystem" for category in GOOGLE_CATEGORIES}
    for ci_root in (ROOT_CI, BACKEND_CI):
        actual = {
            path.name
            for path in ci_root.glob("ci_google_*_ecosystem")
            if path.is_dir() and path.name != "ci_google_ecosystem"
        }
        assert actual == expected
