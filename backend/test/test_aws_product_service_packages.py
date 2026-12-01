"""Exercise all generated AWS official-source Core/API managers."""
from __future__ import annotations
import importlib.util
import json
import re
import unicodedata
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
CORE=ROOT/"backend/core/global_ecosystem/global_core_ecosystem/aws_core_ecosystem"
API=ROOT/"backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem"

def slug(value: str) -> str:
    value=unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+","_",value).strip("_")

def check(root: Path, folder: str, expected: str, ecosystem: str) -> None:
    path=root/folder
    for name in ("__init__.py","manager.py","manager.php","README.md"):
        assert (path/name).is_file(),str(path/name)
    manager_path=path/"manager.py"
    compile(manager_path.read_text(encoding="utf-8"),str(manager_path),"exec")
    spec=importlib.util.spec_from_file_location("aws_generated_"+ecosystem+"_"+slug(expected),manager_path)
    assert spec and spec.loader
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    manager=module.get_manager()
    metadata=manager.metadata()
    assert metadata["official_name"]==expected
    status=manager.status()
    assert status["provider"]=="aws" and status["ecosystem_type"]==ecosystem
    assert status["catalog_only"] is True
    assert status["live_connection_verified"] is False
    assert manager.health()["network_requests_enabled"] is False

def test_every_documentation_overview_entry_has_working_core_package():
    data=json.loads((API/"aws_official_documentation_inventory.json").read_text(encoding="utf-8"))
    assert len(data["entries"])==203
    for entry in data["entries"]:
        check(CORE,"aws_"+slug(entry["official_name"])+"_core_ecosystem",entry["official_name"],"core")

def test_every_general_reference_entry_has_working_api_package():
    data=json.loads((API/"aws_official_service_inventory.json").read_text(encoding="utf-8"))
    assert len(data["entries"])==269
    for entry in data["entries"]:
        check(API,"aws_"+slug(entry["official_name"])+"_api_ecosystem",entry["official_name"],"api")
