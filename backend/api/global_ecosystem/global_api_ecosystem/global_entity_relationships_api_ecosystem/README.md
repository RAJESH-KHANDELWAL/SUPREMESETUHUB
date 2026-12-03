# GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM

A shared, read-only API surface for source-aware directed relationships between canonical entities. API transport delegates relationship semantics to the canonical CORE policy.

## Package layout

- `manager.py` / `manager.php`: root package entry points.
- `routes.py`: HTTP route declarations, including CORE-backed validation.
- `service.py`: read-only local relationship registry.
- `integration/core_adapter.py`: in-process adapter to the canonical CORE manager and policy.
- `integration/contract.json`: shared API-to-CORE contract.
- `category_inventory.json` and `category_loader.py`: 38 implemented category package entries.
- `official_global_inventory/global_relationships_master_inventory.json`: project-curated master inventory covering 49 relationship domains and cross-cutting classification requirements.
- `coverage_areas/`: area-specific relationship and query contracts for all 301 master-inventory coverage areas.
- `schema/`: JSON Schema contracts.
- `data/`: local relationship records, standards references and capability registry.
- `test/`: API contract tests.
- Each category package has API-specific modules and entry points.

## Folder-count status — corrected

The previous documentation counted recursive directories (including nested folders under `coverage_matrix/`) and incorrectly described that recursive count as satisfying the direct-child-folder requirement.

At audited `main` revision `83cc7e79be8915f71092de0d0c4e9f443c80668c`:
- **49 direct child directories** are visible immediately inside this API ecosystem root.
- **36** are named `*_ecosystem` category packages.
- This is **not** the requested minimum of 2,468 direct relationship-package folders.
- The earlier recursive snapshot is historical and is not proof of the direct-folder target.

The 49-domain master inventory and 301 coverage areas are project-curated taxonomy inputs, not a universal official taxonomy. New direct packages must have distinct, documented relationship scopes; numbered or duplicate placeholder folders do not count as valid domain coverage.

## Runtime API-to-CORE integration

The API adapter imports the canonical CORE manager and delegates relationship validation to CORE policy. The API does not maintain a second authoritative predicate policy.

- `GET /api/v1/global-api-ecosystem/global/entity-relationships/integration-status` reports in-process CORE availability.
- `POST /api/v1/global-api-ecosystem/global/entity-relationships/validate` validates one submitted relationship record through CORE. It does not persist the record.
- CORE import failures are surfaced as HTTP 503; policy rejection is surfaced as HTTP 422.

This is in-process package integration only. It does not establish external provider connectivity, authentication, persistence, identity verification, consent verification or independent verification of real-world claims.

## Existing endpoints

- GET /api/v1/global-api-ecosystem/global/entity-relationships/status
- GET /api/v1/global-api-ecosystem/global/entity-relationships?entity_id=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships?relationship_type=...
- GET /api/v1/global-api-ecosystem/global/entity-relationships/categories
- GET /api/v1/global-api-ecosystem/global/entity-relationships/official-sources
- GET /api/v1/global-api-ecosystem/global/entity-relationships/official-sources/{source_id}

## Safety

Do not infer ownership, affiliation, consent, licensing or API access from names or directory listings. Record source, jurisdiction, effective dates and review status. Sensitive personal data requires lawful purpose, minimization, access controls and applicable consent. Adult-related domains must remain lawful, age-restricted to adults and consent-based.
