import sys
from pathlib import Path
import hashlib
import json
import pytest

ROOT = next(p for p in Path(__file__).resolve().parents if (p / ".github").is_dir())
sys.path.insert(0, str(ROOT / "backend/wordpress/global_ecosystem/global_wordpress_ecosystem/deployment/global_ecosystem/global_deployment_ecosystem"))
from wordpress_mirror_staging import stage

def test_stage(tmp_path):
    dest = tmp_path / "stage"
    stage(ROOT, dest)
    manifest = json.loads((dest / "manifest.json").read_text())
    for relative, digest in manifest["files"].items():
        assert hashlib.sha256((dest / "SUPREMESETUHUB" / relative).read_bytes()).hexdigest() == digest
    for gate in ("supremesetuhub/supremesetuhub.php", "dr-rajesh-khandelwal-ibc/dr-rajesh-khandelwal-ibc.php"):
        assert (dest / "wordpress-gates" / gate).is_file()
    with pytest.raises(FileExistsError):
        stage(ROOT, dest)
