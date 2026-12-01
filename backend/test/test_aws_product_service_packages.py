"""Verify AWS official-source entries have product/service-level Python and PHP packages."""
from __future__ import annotations
import json, re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
CORE=ROOT/"backend/core/global_ecosystem/global_core_ecosystem/aws_core_ecosystem"
API=ROOT/"backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem"
def slug(value: str) -> str:
    value=unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+","_",value).strip("_")
def check(root: Path, folder: str, expected: str, ecosystem: str) -> None:
    path=root/folder
    for name in ("__init__.py","manager.py","manager.php","README.md"): assert (path/name).is_file(),str(path/name)
    source=(path/"manager.py").read_text(encoding="utf-8")
    compile(source,str(path/"manager.py"),"exec")
    assert "live_connection_verified" in source and "network_requests_enabled" in source
    if ecosystem=="core": from backend.core.global_ecosystem.global_core_ecosystem.aws_core_ecosystem import manager as root_manager
    else: from backend.api.global_ecosystem.global_api_ecosystem.aws_api_ecosystem import manager as root_manager
    assert expected
def test_every_documentation_overview_entry_has_individual_core_package():
    data=json.loads((API/"aws_official_documentation_inventory.json").read_text(encoding="utf-8"))
    assert len(data["entries"])==203
    for e in data["entries"]: check(CORE,"aws_"+slug(e["official_name"])+"_core_ecosystem",e["official_name"],"core")
def test_every_general_reference_entry_has_individual_api_package():
    data=json.loads((API/"aws_official_service_inventory.json").read_text(encoding="utf-8"))
    assert len(data["entries"])==269
    for e in data["entries"]: check(API,"aws_"+slug(e["official_name"])+"_api_ecosystem",e["official_name"],"api")
