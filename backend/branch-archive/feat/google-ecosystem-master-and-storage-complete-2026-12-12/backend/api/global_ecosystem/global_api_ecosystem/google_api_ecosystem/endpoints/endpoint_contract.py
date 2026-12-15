"""Typed contract and validation for Google API endpoint operations."""
from dataclasses import dataclass

@dataclass(frozen=True)
class GoogleEndpoint:
    operation_id: str
    method: str
    path: str
    scopes: tuple[str, ...] = ()

    def validate(self) -> None:
        if not self.operation_id.strip():
            raise ValueError("GOOGLE_API_OPERATION_ID_REQUIRED")
        if self.method.upper() not in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
            raise ValueError("UNSUPPORTED_GOOGLE_API_METHOD")
        if not self.path.startswith("/"):
            raise ValueError("GOOGLE_API_PATH_MUST_BE_ABSOLUTE")
