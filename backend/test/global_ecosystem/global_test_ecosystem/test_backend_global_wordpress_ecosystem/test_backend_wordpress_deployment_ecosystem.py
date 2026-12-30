import importlib.util
from pathlib import Path
import re

ROOT = next(p for p in Path(__file__).resolve().parents if (p / ".github").is_dir())
SOURCE = ROOT / "backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem" / "wordpress_deployment.py"
spec = importlib.util.spec_from_file_location("wordpress_deployment", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_manifest():
    manifest = module.build_manifest(ROOT)
    assert manifest["remote_deployment"] is False
    assert manifest["mirror_root"] == "SUPREMESETUHUB"
    files = manifest["files"]
    assert any(p.endswith("/supreme_setu_hub/supreme_setu_hub.php") for p in files)
    assert any(p.endswith("/dr_rajesh_khandelwal_ibc/dr-rajesh-khandelwal-ibc.php") for p in files)
    assert all(re.fullmatch(r"[0-9a-f]{64}", digest) for digest in files.values())

def test_manifest_repeatable():
    assert module.build_manifest(ROOT) == module.build_manifest(ROOT)
