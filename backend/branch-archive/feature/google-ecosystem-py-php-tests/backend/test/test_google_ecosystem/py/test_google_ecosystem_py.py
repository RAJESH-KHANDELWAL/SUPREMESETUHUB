"""Python-side structural regression tests for the Google Ecosystem."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
GOOGLE_ROOT = REPO_ROOT / "backend/global_ecosystem/google_ecosystem"
TEST_ROOT = Path(__file__).resolve().parents[1]


def test_google_ecosystem_python_and_php_entry_points_exist():
    assert (GOOGLE_ROOT / "manager.py").is_file()
    assert (GOOGLE_ROOT / "manager.php").is_file()
    assert (GOOGLE_ROOT / "google_ecosystem.php").is_file()


def test_existing_google_ecosystem_python_contract_suite_is_preserved():
    expected = (
        "test_google_ecosystem.py",
        "test_google_ecosystem_subsystems.py",
        "test_manager.py",
        "test_official_inventory.py",
        "test_official_source_sync.py",
    )
    for filename in expected:
        assert (TEST_ROOT / filename).is_file(), f"Missing existing regression test: {filename}"


def test_language_test_directories_are_separate():
    assert (TEST_ROOT / "py").is_dir()
    assert (TEST_ROOT / "php").is_dir()
    assert (TEST_ROOT / "php/test_google_ecosystem_php.php").is_file()
