"""Global Bada Business API ecosystem package entry point.

Expose the business API router and the master industry registry from their
canonical modules while preserving the existing package import contract.
"""

from .industry_api_ecosystems.registry import (
    INDUSTRY_ECOSYSTEMS,
    get_industry_ecosystem,
    list_industry_ecosystems,
)
from .industry_api_ecosystems.service import IndustryEcosystemService
from .routes import router
from .manager import (
    get_link_catalog as get_provider_link_catalog,
    get_link_by_id as get_provider_link_by_id,
    list_group_links as list_provider_link_group,
    validate_link_catalog as validate_provider_link_catalog,
)
from .global_services_api_ecosystem import router as global_services_api_router
from .global_work_business_api_ecosystem import router as global_work_business_api_router
from .global_vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_service_work_business_api_ecosystem import router as global_culture_service_work_business_api_router

__all__ = [
    "router",
    "global_services_api_router",
    "global_work_business_api_router",
    "global_culture_service_work_business_api_router",
    "INDUSTRY_ECOSYSTEMS",
    "get_industry_ecosystem",
    "list_industry_ecosystems",
    "IndustryEcosystemService",
    "get_provider_link_catalog",
    "get_provider_link_by_id",
    "list_provider_link_group",
    "validate_provider_link_catalog",
]
