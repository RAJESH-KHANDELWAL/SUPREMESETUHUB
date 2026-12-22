import json
from pathlib import Path
ROOT=Path(__file__).parent
def test_registry():
 d=json.loads((ROOT/"provider_directory_registry.json").read_text()); assert d["provider_count"]==len(d["providers"]); assert len({p["provider_id"] for p in d["providers"]})==d["provider_count"]
def test_packages():
 d=json.loads((ROOT/"provider_directory_registry.json").read_text())
 for p in d["providers"]:
  b=ROOT/p["package_path"]; assert (b/"manager.py").is_file() and (b/"manager.php").is_file()
  for m in d["core_modules"]: assert (b/m/"module.json").is_file() and (b/m/"manager.py").is_file() and (b/m/"manager.php").is_file()
