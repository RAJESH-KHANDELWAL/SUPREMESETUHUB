"""Manager for the paid service/work/business layer."""
from __future__ import annotations
from typing import Any
from .catalog import get_catalog
from .service import HomemakerCaretakerBusinessService

class HomemakerCaretakerBusinessManager:
    def __init__(self):
        self.service=HomemakerCaretakerBusinessService()

    def catalog(self) -> dict[str, Any]:
        return get_catalog()

    def status(self) -> dict[str, Any]:
        return self.service.status()

    def list_service_lines(self) -> list[dict[str, Any]]:
        return self.service.list_service_lines()

    def validate_service_offering(self, offering: dict[str, Any]) -> list[str]:
        return self.service.validate_service_offering(offering)

def get_manager() -> HomemakerCaretakerBusinessManager:
    return HomemakerCaretakerBusinessManager()

__all__=["HomemakerCaretakerBusinessManager","get_manager"]
