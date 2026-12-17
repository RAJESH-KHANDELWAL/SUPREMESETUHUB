"""Structural tests for all Global AI API domain module packages."""
import ast, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
REGISTRY=json.loads((ROOT/"domain_registry.json").read_text(encoding="utf-8"))
EXPECTED={"providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"}
def test_all_api_domain_module_packages():
 assert REGISTRY["domain_count"]==43 and len(REGISTRY["domains"])==43
 for domain in REGISTRY["domains"]:
  package=ROOT/domain["package"]
  assert (package/"manager.py").is_file() and (package/"manager.php").is_file()
  assert (package/"modules"/"manager.py").is_file() and (package/"modules"/"manager.php").is_file()
  assert {m["id"] for m in domain["modules"]}==EXPECTED
  assert all(m["status"]=="NOT_CONFIGURED" for m in domain["modules"])
  for module in domain["modules"]:
   folder=package/module["path"]
   assert (folder/"manager.py").is_file() and (folder/"manager.php").is_file() and (folder/"module.json").is_file()
   source=(folder/"manager.py").read_text(encoding="utf-8")
   ast.parse(source)
   assert 'LAYER = "API"' in source
