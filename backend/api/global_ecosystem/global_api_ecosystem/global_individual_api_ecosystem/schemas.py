"""Typed response contracts for Individual API metadata."""
from typing import Any, TypedDict

class IndividualModule(TypedDict):
    module_id: str
    name: str
    api_folder: str
    core_folder: str
    status: str
    connected: bool

class IndividualAPIStatus(TypedDict):
    ecosystem: dict[str, Any]
    health: dict[str, Any]
