from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[7]
SOURCE = REPOSITORY_ROOT / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_google_ecosystem/py_google_integration_ecosystem/test_google_integration_ecosystem.py"
if not SOURCE.is_file():
    raise FileNotFoundError(f"Canonical Google INTEGRATION tests are missing: {SOURCE}")
_WRAPPER_FILE = __file__
__file__ = str(SOURCE)
exec(compile(SOURCE.read_text(encoding="utf-8"), str(SOURCE), "exec"), globals())
__file__ = _WRAPPER_FILE
