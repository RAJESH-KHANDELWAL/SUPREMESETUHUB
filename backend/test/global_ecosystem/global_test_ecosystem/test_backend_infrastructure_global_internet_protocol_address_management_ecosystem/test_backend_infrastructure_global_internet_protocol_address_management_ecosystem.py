"""Validate the IP address management package and all its Python sources."""
import ast
from pathlib import Path


def test_ip_address_management_package():
    backend = Path(__file__).resolve().parents[4]
    target = backend / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/ip_address_management"
    assert (target / "__init__.py").is_file()
    assert (target / "global_ecosystem/global_ip_address_management_ecosystem/manager.py").is_file()
    sources = sorted(target.rglob("*.py"))
    assert sources
    for source in sources:
        ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
