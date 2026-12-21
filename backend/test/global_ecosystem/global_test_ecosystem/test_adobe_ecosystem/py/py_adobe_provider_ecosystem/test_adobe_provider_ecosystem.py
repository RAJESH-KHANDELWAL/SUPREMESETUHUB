"""Compatibility entry point for Adobe Provider Ecosystem tests."""
from pathlib import Path
import runpy

REPOSITORY_ROOT = Path(__file__).resolve().parents[7]
CANONICAL_TEST = (
    REPOSITORY_ROOT
    / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem"
    / "py_adobe_ecosystem/py_adobe_provider_ecosystem/test_adobe_provider_ecosystem.py"
)
if not CANONICAL_TEST.is_file():
    raise FileNotFoundError(f"Canonical Adobe Provider Python test is missing: {CANONICAL_TEST}")
runpy.run_path(str(CANONICAL_TEST), run_name="__main__")
