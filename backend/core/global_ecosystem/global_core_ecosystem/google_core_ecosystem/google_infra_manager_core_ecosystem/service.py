"""GOOGLE-INFRA-MANAGER-CORE-ECOSYSTEM product-family Core service."""
from ..module_service import GoogleProductCoreService


class GoogleInfraManagerCoreEcosystemService(GoogleProductCoreService):
    ECOSYSTEM_ID = "GOOGLE-INFRA-MANAGER-CORE-ECOSYSTEM"


__all__ = ["GoogleInfraManagerCoreEcosystemService"]
