"""Typed defaults for Google provider configuration."""

from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class GoogleConfig:
    enabled: bool = False
    environment: str = "development"
    project_id: str = ""
    region: str = "asia-south1"
    default_location: str = "asia-south1"
    credentials_path: str = ""
    request_timeout_seconds: int = 30
    max_retries: int = 3

    def as_dict(self) -> Mapping[str, Any]:
        return {
            "enabled": self.enabled,
            "environment": self.environment,
            "project_id": self.project_id,
            "region": self.region,
            "default_location": self.default_location,
            "credentials_path": self.credentials_path,
            "request_timeout_seconds": self.request_timeout_seconds,
            "max_retries": self.max_retries,
        }
