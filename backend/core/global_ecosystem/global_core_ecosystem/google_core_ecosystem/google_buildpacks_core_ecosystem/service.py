"""GOOGLE-BUILDPACKS-CORE-ECOSYSTEM product-family Core service."""
from ..module_service import GoogleProductCoreService


class GoogleBuildpacksCoreEcosystemService(GoogleProductCoreService):
    ECOSYSTEM_ID = "GOOGLE-BUILDPACKS-CORE-ECOSYSTEM"


__all__ = ["GoogleBuildpacksCoreEcosystemService"]
