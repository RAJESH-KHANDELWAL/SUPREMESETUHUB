from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[1]

def test_category_manifest_and_core_modules_exist():
    manifest = json.loads((BASE / "ecosystem_manifest.json").read_text(encoding="utf-8"))
    assert manifest["implementation_level"] == "REFERENCE_MODULES"
    for relative in ("ecosystem_config.py", "service.py", "models/entity_reference.py", "schemas/validation.py", "security/policy.py", "services/manager.py", "tests/test_relationship.py"):
        assert (BASE / relative).is_file(), relative
