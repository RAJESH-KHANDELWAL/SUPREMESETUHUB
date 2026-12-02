"""Structural tests for the 43 Global AI CORE domain module managers."""
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = json.loads((ROOT / "domain_registry.json").read_text(encoding="utf-8"))

def test_all_core_domains_have_seven_module_contracts():
    assert REGISTRY["domain_count"] == 43
    assert len(REGISTRY["domains"]) == 43
    for domain in REGISTRY["domains"]:
        package = ROOT / domain["package"]
        assert (package / "manager.py").is_file()
        assert (package / "manager.php").is_file()
        module_dir = package / "modules"
        assert (module_dir / "manager.py").is_file()
        assert (module_dir / "manager.php").is_file()
        source = (module_dir / "manager.py").read_text(encoding="utf-8")
        ast.parse(source)
        assert 'LAYER = "CORE"' in source or 'LAYER="CORE"' in source
        assert len(domain["modules"]) == 7
        assert {m["id"] for m in domain["modules"]} == {"taxonomy","capabilities","knowledge","workflows","governance","schemas","services"}
