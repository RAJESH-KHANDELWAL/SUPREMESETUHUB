"""Structural and Python syntax checks for a backend global infrastructure component."""
from pathlib import Path
import ast


def test_file_transfer_protocol_infrastructure():
    component = "file_transfer_protocol"
    root = next((p for p in Path(__file__).resolve().parents if (p / "backend/infrastructure/manager.py").is_file()), None)
    assert root is not None, "Repository root not found."
    target = root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem" / component
    assert target.is_dir(), f"Missing component directory: {target}"
    assert (target / "__init__.py").is_file(), f"Missing __init__.py: {target}"
    sources = sorted(target.rglob("*.py"))
    assert sources, f"No Python source files found: {target}"
    for source in sources:
        ast.parse(source.read_text(encoding="utf-8"), filename=str(source))


if __name__ == "__main__":
    test_file_transfer_protocol_infrastructure()
