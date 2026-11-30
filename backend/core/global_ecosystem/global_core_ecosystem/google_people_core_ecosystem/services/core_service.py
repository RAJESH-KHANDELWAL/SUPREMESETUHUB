"""Application-neutral operations facade for Google People Core metadata."""
from ..capabilities.catalog import CAPABILITIES
from ..service import GooglePeopleCoreService


class GooglePeopleCoreOperations:
    def status(self) -> dict:
        return GooglePeopleCoreService().status()

    def capabilities(self) -> dict:
        return dict(CAPABILITIES)


__all__ = ["GooglePeopleCoreOperations"]
