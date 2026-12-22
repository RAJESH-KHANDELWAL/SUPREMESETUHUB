"""Contract tests for four independent SUPREMESETUHUB platform manifests."""
import importlib.util, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[6]
PLATFORMS=[("codesetuhub","global_codesetuhub_ecosystem","CodeSetuHub"),("webpress","global_webpress_ecosystem","WebPress"),("websetuhub","global_websetuhub_ecosystem","WebSetuHub"),("globalsetuhub","global_setuhub_ecosystem","GlobalSetuHub")]
def test_four_platforms_have_distinct_manifests_and_managers():
 ids=set()
 for root,eco,name in PLATFORMS:
  package=ROOT/"backend"/root/"global_ecosystem"/eco
  manifest=json.loads((package/"ecosystem_manifest.json").read_text(encoding="utf-8"))
  assert manifest["product_name"]==name and manifest["ecosystem_id"] not in ids
  ids.add(manifest["ecosystem_id"])
  assert manifest["implementation_status"]=="ARCHITECTURE_FOUNDATION"
  assert manifest["runtime_status"]=="NOT_DEPLOYED" and manifest["production_ready"] is False
  spec=importlib.util.spec_from_file_location(name+"Manager",package/"manager.py")
  module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
  manager=module.get_manager()
  assert manager.get_metadata()["ecosystem_id"]==manifest["ecosystem_id"]
  assert manager.get_readiness()["runtime_ready"] is False
  assert (package/"manager.php").is_file()
def test_existing_wordpress_and_github_layers_remain_separate():
 assert (ROOT/"backend/wordpress/global_ecosystem/global_wordpress_ecosystem/manager.py").is_file()
 assert (ROOT/"backend/global_ecosystem/github_ecosystem/service.py").is_file()
