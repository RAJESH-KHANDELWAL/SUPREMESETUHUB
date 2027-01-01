"""Offline checks for the Google package layout. Can also run directly."""
from pathlib import Path
from runpy import run_path

BASE = Path(__file__).resolve().parent
LAYER = BASE.parents[3]
ROOT = LAYER.parent if LAYER.name == "backend" else LAYER
REGISTRY = LAYER / "py/global_ecosystem/global_py_ecosystem/py_google_ecosystem/py_google_ecosystem.py"


def check(scope: str, source: str, check_file: str) -> None:
    route = run_path(str(REGISTRY))["resolve"](scope)
    assert route["source"] == source
    assert route["check"].endswith("/" + check_file)
    assert route["workflow"] == f".github/workflows/workflow_google_{scope}_ecosystem.yml"
    for field in ("source", "check", "workflow"):
        path = (ROOT / route[field]).resolve()
        assert path.is_relative_to(ROOT) and path.is_file() and path.stat().st_size, path
    if scope.endswith("_governance_core"):
        text = (ROOT / source).read_text(encoding="utf-8")
        assert "https://" in text


def test_google_registry() -> None:
    registry = run_path(str(REGISTRY))
    routes = registry["inventory"]()
    assert len(routes) == 15
    for invalid in ("", "../core", "unregistered"):
        try:
            registry["resolve"](invalid)
        except ValueError:
            continue
        raise AssertionError(f"Unexpected Google scope accepted: {invalid}")


if __name__ == "__main__":
    test_google_registry()
    for scope in run_path(str(REGISTRY))["SCOPES"]:
        parent = BASE / "test_google_core_ecosystem" if scope.endswith("_governance_core") else BASE
        name = f"test_google_{scope}_ecosystem"
        run_path(str(parent / name / f"{name}.py"))[name]()
    print("Google Python registry and all 15 routes passed")
