"""Manager for the PROVIDER_GOVERNANCE Adobe Core domain."""

from ..domain_runtime import AdobeCoreDomainManager


class AdobeProviderGovernanceDomainManager(AdobeCoreDomainManager):
    DOMAIN_ID = "PROVIDER_GOVERNANCE"


def get_manager() -> AdobeProviderGovernanceDomainManager:
    return AdobeProviderGovernanceDomainManager()


__all__ = ["AdobeProviderGovernanceDomainManager", "get_manager"]
