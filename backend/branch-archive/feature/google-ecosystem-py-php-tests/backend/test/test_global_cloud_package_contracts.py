"""Offline structural checks for Global Cloud CORE/API packages."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CORE=ROOT/"core/global_ecosystem/global_core_ecosystem/global_cloud_core_ecosystem"
API=ROOT/"api/global_ecosystem/global_api_ecosystem/global_cloud_api_ecosystem"
CM=["authentication","capabilities","docs","events","lifecycle","models","schemas","security","services","tests"]
AM=["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]
def test_cloud_provider_registries_align():
    c=json.loads((CORE/"provider_package_registry.json").read_text())
    a=json.loads((API/"official_api_registry.json").read_text())
    assert c["provider_count"]==a["provider_count"]==41
    assert {x["provider_id"] for x in c["packages"]}=={x["provider_id"] for x in a["providers"]}
def test_all_provider_modules_have_python_php_and_metadata():
    c=json.loads((CORE/"provider_package_registry.json").read_text())
    a=json.loads((API/"official_api_registry.json").read_text())
    for row,mods in [(x,CM) for x in c["packages"]]+[(x,AM) for x in a["providers"]]:
        base=ROOT/row["package_path"].split("backend/",1)[-1]
        assert (base/"manager.py").is_file() and (base/"manager.php").is_file()
        assert (base/"provider.json").is_file()
        for m in mods:
            d=base/"modules"/m
            assert (d/"manager.py").is_file() and (d/"manager.php").is_file()
            assert json.loads((d/"module.json").read_text())["module_id"]==m
def test_cloud_api_does_not_claim_live_connections():
    rows=json.loads((API/"official_api_registry.json").read_text())["providers"]
    assert all(x["integration_status"]=="NOT_CONFIGURED" and x["live_connection_verified"] is False for x in rows)
