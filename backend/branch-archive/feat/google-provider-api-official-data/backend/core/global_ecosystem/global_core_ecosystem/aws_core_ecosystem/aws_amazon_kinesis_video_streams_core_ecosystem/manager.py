"""AWS Core manager backed by the official Documentation Overview snapshot."""
from __future__ import annotations
import json, re, unicodedata
from pathlib import Path
from typing import Any

def _slug(value: str) -> str:
    value=unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+","_",value).strip("_")

class AwsProductCoreManager:
    def __init__(self) -> None:
        root=Path(__file__).resolve().parents[6]
        self._inventory=json.loads((root/"backend/api/global_ecosystem/global_api_ecosystem/aws_api_ecosystem/aws_official_documentation_inventory.json").read_text(encoding="utf-8"))
        self._package_id=Path(__file__).resolve().parent.name.removeprefix("aws_").removesuffix("_core_ecosystem")
        self._entry=next((e for e in self._inventory["entries"] if _slug(e["official_name"])==self._package_id),None)
        if self._entry is None: raise LookupError(f"AWS Documentation Overview entry not found: {self._package_id}")
    def metadata(self) -> dict[str, Any]: return dict(self._entry)
    def status(self) -> dict[str, Any]:
        return {"success":True,"provider":"aws","ecosystem_type":"core","catalog_only":True,"connected":False,"live_connection_verified":False,"metadata":self.metadata()}
    def health(self) -> dict[str, Any]: return {"healthy":True,"mode":"metadata_only","network_requests_enabled":False}

def get_manager() -> AwsProductCoreManager: return AwsProductCoreManager()
__all__=["AwsProductCoreManager","get_manager"]
