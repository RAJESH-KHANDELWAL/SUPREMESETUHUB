from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]

def test_api_category_manifest_and_modules_exist():
    manifest = json.loads((BASE / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert manifest["write_api_enabled"] is False
    for relative in ("ecosystem_config.py", "manager.py", "manager.php", "service.py", "endpoints/router.py", "schemas/contracts.py", "auth/policy.py", "services/handler.py", "events/contracts.py"):
        assert (BASE / relative).is_file(), relative
