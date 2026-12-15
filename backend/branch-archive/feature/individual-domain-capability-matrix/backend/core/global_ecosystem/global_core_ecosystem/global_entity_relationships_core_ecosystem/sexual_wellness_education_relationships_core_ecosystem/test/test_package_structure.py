from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]

def test_category_manifest_and_core_modules_exist():
    manifest = json.loads((BASE / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert manifest["implementation_level"] == "REFERENCE_MODULES"
    for directory in ("model", "schema", "service", "event", "test"):
        assert (BASE / directory).is_dir(), directory
    for relative in ("ecosystem_config.py", "service.py", "model/entity_reference.py", "schema/validation.py", "security/policy.py", "service/manager.py", "test/test_relationship.py"):
        assert (BASE / relative).is_file(), relative
