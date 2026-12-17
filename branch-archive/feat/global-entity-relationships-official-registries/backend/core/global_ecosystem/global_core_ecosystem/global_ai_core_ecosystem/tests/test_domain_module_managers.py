"""Structural tests for all Global AI CORE domain module packages."""
import ast, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REGISTRY=json.loads((ROOT/"domain_registry.json").read_text(encoding="utf-8"))
EXPECTED={"taxonomy","capabilities","knowledge","workflows","governance","schemas","services"}
def test_all_core_domain_module_packages():
 assert REGISTRY["domain_count"]==43 and len(REGISTRY["domains"])==43
 for domain in REGISTRY["domains"]:
  package=ROOT/domain["package"]
  assert (package/"manager.py").is_file() and (package/"manager.php").is_file()
  assert (package/"modules"/"manager.py").is_file() and (package/"modules"/"manager.php").is_file()
  assert {m["id"] for m in domain["modules"]}==EXPECTED
  for module in domain["modules"]:
   folder=package/module["path"]
   assert (folder/"manager.py").is_file() and (folder/"manager.php").is_file() and (folder/"module.json").is_file()
   ast.parse((folder/"manager.py").read_text(encoding="utf-8"))
