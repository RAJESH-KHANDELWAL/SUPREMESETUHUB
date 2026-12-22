# GLOBAL BADA BUSINESS API ECOSYSTEM

This package is the API implementation exposed by the top-level BADA BUSINESS ECOSYSTEM.

Product/domain ownership belongs to:

`backend/global_ecosystem/global_bada_business_ecosystem/`

The API package owns HTTP transport, route handlers, request/response schemas, business taxonomy, industry registries, capability contracts and integrations. It consumes platform-owned links and program resources from the top-level Bada Business Ecosystem catalog; it must not maintain duplicate provider referral/course catalogs.

## Community course API packages

- `community_49_gmail_basics/` — GMAIL BASICS (Course ID 49) read-only API facade. It delegates to the matching Global Bada Business CORE package and does not duplicate the canonical provider link.

## Provider link directory

- Python API manager: `manager.py`
- PHP API manager: `manager.php`
- Canonical data owner: `GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM`
- Shared source of truth: `backend/global_ecosystem/global_bada_business_ecosystem/links/bada_business_link_registry.json`

The API exposes these read-only endpoints under `/api/v1/global-ecosystem/business`:

- `GET /provider-links` — all provider link groups and link records
- `GET /provider-links/{link_id}` — one link by stable ID
- `GET /provider-links/groups/{group_id}` — links in one group
- `GET /provider-links-integrity` — duplicate-ID and HTTPS URL integrity check

These endpoints return catalog metadata only. They do not proxy external pages, authenticate users with Bada Business, initiate purchases, or claim an official public Bada Business API.

## API router

The existing router and nested API modules remain in this location to preserve current import paths, route registration and integration compatibility. The top-level package exposes the router through:

`backend/global_ecosystem/global_bada_business_ecosystem/api_ecosystem/`

## Integration status

Provider references are metadata only. They do not imply a partnership, official developer API access, authentication or live external connectivity.

## Dedicated service and work/business APIs

- `global_services_api_ecosystem/` exposes the canonical Services, Platforms & Technology Integrations category catalogue through dedicated service routes.
- `global_work_business_api_ecosystem/` aggregates the A–Z work/business taxonomy, freelance/gig specialization registry and Jobs/Careers status without copying their canonical records.

Both routers are mounted by this package's main `routes.py` under the existing `/api/v1/global-ecosystem/business` prefix. These endpoints are taxonomy/discovery APIs; they do not imply live providers, vacancies, verified clients or payment execution.

## Cultural service, work and business API

- `global_vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_service_work_business_api_ecosystem/` provides the cultural service/work/business API facade for catalogue discovery, search, AI context and records.
- The package is mounted by the parent `routes.py` and exported by `__init__.py`; its endpoints are served under `/api/v1/global-ecosystem/business/culture-service-work-business/`.
- CORE, ENGINE, AI, DATABASE, STORAGE and CLOUD remain separately owned layers. This API facade composes those layers and does not duplicate their implementations.
- The module is taxonomy/discovery infrastructure; it does not claim live providers, jobs, gigs, service availability or payment execution.
