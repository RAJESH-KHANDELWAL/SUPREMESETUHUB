"""Canonical Google product identity contract."""
from dataclasses import dataclass

@dataclass(frozen=True)
class GoogleProductIdentity:
    product_id: str
    canonical_name: str
    category: str
    lifecycle: str = "ACTIVE"

    def validate(self) -> None:
        if not self.product_id.strip() or not self.canonical_name.strip():
            raise ValueError("GOOGLE_PRODUCT_ID_AND_NAME_REQUIRED")
        if self.lifecycle not in {"ACTIVE", "BETA", "DEPRECATED", "RETIRED"}:
            raise ValueError("INVALID_GOOGLE_PRODUCT_LIFECYCLE")
