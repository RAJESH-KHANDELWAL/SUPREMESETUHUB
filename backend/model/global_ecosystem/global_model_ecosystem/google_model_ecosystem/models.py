"""Provider-neutral, secret-free Google ecosystem model contracts."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class GoogleProviderReference:
    project_id: str | None = None
    region: str | None = None
    service: str | None = None
    environment: str = "development"

    def validate(self):
        if self.project_id is not None and not self.project_id.strip():
            raise ValueError("project_id cannot be blank")
        if self.region is not None and not self.region.strip():
            raise ValueError("region cannot be blank")
        if self.service is not None and not self.service.strip():
            raise ValueError("service cannot be blank")
        if self.environment not in {"development", "staging", "production"}:
            raise ValueError("Unsupported environment")
        return self
