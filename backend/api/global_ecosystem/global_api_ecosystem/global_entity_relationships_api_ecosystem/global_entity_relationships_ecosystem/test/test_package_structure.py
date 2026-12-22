from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]

def test_api_category_manifest_and_modules_exist():
    manifest = json.loads((BASE / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert manifest["write_api_enabled"] is False
    for directory in ("model", "schema", "service", "event", "test"):
        assert (BASE / directory).is_dir(), directory
    for relative in ("ecosystem_config.py", "manager.py", "manager.php", "service/__init__.py", "model/entity_reference.py", "model/relationship.py", "endpoints/router.py", "schema/contracts.py", "auth/policy.py", "service/handler.py", "event/contracts.py", "test/test_package_structure.py"):
        assert (BASE / relative).is_file(), relative
