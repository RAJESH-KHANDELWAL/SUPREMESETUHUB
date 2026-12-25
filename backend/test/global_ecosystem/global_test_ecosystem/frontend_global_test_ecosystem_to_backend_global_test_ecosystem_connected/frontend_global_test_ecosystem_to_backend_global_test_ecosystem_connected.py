from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[5]
SOURCE = REPO_ROOT / "frontend/test/global_ecosystem/global_test_ecosystem"
TARGET = REPO_ROOT / "backend/test/global_ecosystem/global_test_ecosystem"

def test_frontend_to_backend_global_test_ecosystem_connection_directories_exist():
    assert SOURCE.is_dir(), f"Missing frontend source test ecosystem: {SOURCE}"
    assert TARGET.is_dir(), f"Missing backend target test ecosystem: {TARGET}"
    for language in ("py", "php"):
        assert (SOURCE / language).is_dir(), f"Missing frontend source {language} directory"
        assert (TARGET / language).is_dir(), f"Missing backend target {language} directory"
