"""Filesystem architecture check: root test package to frontend test package."""
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SOURCE_TEST = REPOSITORY_ROOT / "root/test"
TARGET_TEST = REPOSITORY_ROOT / "frontend/test"


def test_root_test_to_frontend_test_directory_connection():
    assert SOURCE_TEST.is_dir(), f"Missing source test directory: {SOURCE_TEST}"
    assert TARGET_TEST.is_dir(), f"Missing target test directory: {TARGET_TEST}"
    assert (SOURCE_TEST / "__init__.py").is_file(), f"Missing source test package marker: {SOURCE_TEST}"
    assert (TARGET_TEST / "__init__.py").is_file(), f"Missing target test package marker: {TARGET_TEST}"


if __name__ == "__main__":
    test_root_test_to_frontend_test_directory_connection()
    print("root test -> frontend test: OK")
