"""Shared request/response contracts for Hosting API."""
from typing import Any
def provider_response(provider_id: str, status: str, data: Any = None) -> dict[str, Any]:
    return {"provider_id": provider_id, "status": status, "data": data}
