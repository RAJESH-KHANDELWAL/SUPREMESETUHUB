"""Provider-neutral business service validation; no booking or payment is simulated."""
from __future__ import annotations
from typing import Any
from .catalog import get_catalog

class HomemakerCaretakerBusinessService:
    def __init__(self):
        self._catalog=get_catalog()

    def status(self) -> dict[str, Any]:
        return {"ecosystem_id":self._catalog["ecosystem_id"],"status":"CATALOG_READY","provider_count":0,"live_marketplace_connected":False}

    def list_service_lines(self) -> list[dict[str, Any]]:
        return [dict(item) for item in self._catalog["service_lines"]]

    def validate_service_offering(self, offering: dict[str, Any]) -> list[str]:
        errors=[]
        for field in ("id","provider_id","service_line_id","description","service_area","source"):
            if not offering.get(field):
                errors.append(f"missing required field: {field}")
        allowed={item["id"] for item in self._catalog["service_lines"]}
        if offering.get("service_line_id") and offering["service_line_id"] not in allowed:
            errors.append("unsupported service_line_id")
        if offering.get("is_public") and not offering.get("verification_status"):
            errors.append("public offerings require verification_status")
        if offering.get("price_amount") is not None and (not isinstance(offering["price_amount"],(int,float)) or offering["price_amount"]<0):
            errors.append("price_amount must be a non-negative number")
        return errors
