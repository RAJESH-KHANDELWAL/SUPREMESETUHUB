from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "legacy_transfer/py_google_config_ecosystem/test_google_config_ecosystem.py"
if not SOURCE.is_file():
    raise FileNotFoundError(f"Canonical Google CONFIG tests are missing: {SOURCE}")
_WRAPPER_FILE = __file__
__file__ = str(SOURCE)
exec(compile(SOURCE.read_text(encoding="utf-8"), str(SOURCE), "exec"), globals())
__file__ = _WRAPPER_FILE
