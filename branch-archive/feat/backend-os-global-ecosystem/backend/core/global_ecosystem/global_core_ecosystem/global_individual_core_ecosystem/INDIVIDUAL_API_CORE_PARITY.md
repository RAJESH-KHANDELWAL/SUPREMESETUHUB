# GLOBAL INDIVIDUAL API ↔ CORE PARITY

## Canonical roots
- API: `backend/api/global_ecosystem/global_api_ecosystem/global_individual_api_ecosystem/`
- CORE: `backend/core/global_ecosystem/global_core_ecosystem/global_individual_core_ecosystem/`

## Domain parity
Both layers register 29 corresponding domain folders using matching slugs and the respective `_api_ecosystem` / `_core_ecosystem` suffixes. API shared-support directories (`integrations/`, `services/`, `tools/`) and CORE's `tests/` are not counted as domain folders.

## Responsibility split
- API: request/response contracts, route boundaries, authentication and consent integration points, external adapters and transport.
- CORE: domain taxonomy, capability metadata, policy, lifecycle/readiness metadata and orchestration.
- Storage/database, runtime execution and UI remain separate responsibilities.

## Google-style architectural reference
Use the provider/product separation documented by `google_api_ecosystem/README.md` and `google_core_ecosystem/PRODUCT_ECOSYSTEM_STANDARD.md`: stable root managers, canonical catalogs, product/domain-specific packages, explicit layer boundaries and truthful connection status. Do not copy Google-specific APIs, products, OAuth scopes or provider claims into Individual.

## Status
Catalog and routing scaffolds only. The 29-domain registry does not mean all modules are production-ready. No live provider connections or real-world age/consent verification are claimed.
