"""Application-neutral operations facade for Google People Core metadata."""
from __future__ import annotations

from typing import Any

from ..capabilities.catalog import CAPABILITIES
from ..service import GooglePeopleCoreService


class GooglePeopleCoreOperations:
    """Expose People product status and capability metadata without API transport."""

    def __init__(self, service: GooglePeopleCoreService | None = None) -> None:
        self._service = service or GooglePeopleCoreService()

    def status(self) -> dict[str, Any]:
        return self._service.status()

    def capabilities(self) -> dict[str, Any]:
        return dict(CAPABILITIES)


__all__ = ["GooglePeopleCoreOperations"]
