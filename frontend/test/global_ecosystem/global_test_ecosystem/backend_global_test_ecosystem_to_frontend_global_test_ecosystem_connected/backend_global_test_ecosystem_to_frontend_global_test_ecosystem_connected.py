from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[5]
SOURCE = REPO_ROOT / "frontend/test/global_ecosystem/global_test_ecosystem"
TARGET = REPO_ROOT / "frontend/test/global_ecosystem/global_test_ecosystem"

def test_global_test_ecosystem_connection_directories_exist():
    assert SOURCE.is_dir(), f"Missing source test ecosystem: {SOURCE}"
    assert TARGET.is_dir(), f"Missing target test ecosystem: {TARGET}"
    for language in ("py", "php"):
        assert (SOURCE / language).is_dir(), f"Missing source {language} directory"
        assert (TARGET / language).is_dir(), f"Missing target {language} directory"
