# Google ENGINE, SERVER and CLOUD — Package Standard

Updated: 2026-12-04

This document records the repository implementation standard for the three Google technical layers. CORE, API, DATABASE and STORAGE remain separate canonical layers. These layer names are repository-defined mappings, not a Google-published taxonomy.

## Canonical roots

- ENGINE: `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`
- SERVER: `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/`
- CLOUD: `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/`

## Shared root package contract

Each layer now has its own scope and manifest, configuration, record models, registry, service, contracts, policy, orchestration entrypoint, Python manager, PHP manager and offline test entrypoint. Domain folders separate authentication/identity, capabilities, documentation, lifecycle, schemas, security, services, tests and layer-specific operational concerns.

## ENGINE and SERVER product-package domains

Every current Google-prefixed ENGINE and SERVER product namespace has a `domains/` package containing:

- `capabilities/README.md`
- `documentation/README.md`
- `lifecycle/README.md`
- `schemas/README.md`
- `security/README.md`
- `tests/README.md`

This added 780 domain README files across 130 product namespace folders (64 ENGINE and 66 SERVER, excluding the official-data support folder). These are implementation scaffolds and documentation boundaries, not claims that Google publishes 130 separate engine/server products.

## CLOUD catalog organization

CLOUD retains 14 documented catalog categories with their own product-reference folders, catalog files, Python/PHP managers and manager tests. The root CLOUD package adds its own identity, lifecycle, networking, observability, billing, compliance, security, schemas, services, operations, official-source and test domains. Cloud catalog record types must distinguish product, API, tool, feature, solution and supporting capability.

## Evidence and status rules

- Use Google-owned primary sources for official claims.
- Record canonical name, source URL, source title, retrieval date, lifecycle status, evidence note and verification state.
- Use `OFFICIAL_VERIFIED`, `OFFICIAL_CANDIDATE`, `REPOSITORY_DEFINED` and `PENDING_VERIFICATION` precisely.
- Never infer a dedicated server/VPS for a Google app merely because a SERVER namespace exists.
- Never claim access to private Google engine internals.
- Keep documentation-reference counts separate from commercial product counts.

## Runtime safety

Managers and tests are offline/read-only by default. Do not commit credentials. API calls, cloud provisioning, billing changes, production deployments and destructive actions require explicit opt-in integration configuration and appropriate authorization.

## Completion boundary

The structural scaffolding is in place. It does not mean every product-specific capability, API endpoint, region, quota, pricing item, SLA, deployment model or lifecycle claim has been independently verified. Product evidence and functional integration tests remain a separate verification phase.


## Current normalized product indexes (2026-12-04)

- ENGINE: `product_ecosystem_index.json` — 64 repository namespaces; 42 name matches against the CORE snapshot of Google's 76-name public products directory. All ENGINE technical mappings remain `NOT_YET_VERIFIED`.
- SERVER: `product_ecosystem_index.json` — 66 repository namespaces; 40 name matches against the same public directory snapshot. All SERVER technical mappings remain `NOT_YET_VERIFIED`.
- CLOUD: `product_ecosystem_index.json` — 188 official documentation-reference entries across 14 categories, normalized from the existing `catalog.json` snapshot. All technical mappings remain `NOT_YET_VERIFIED`.
- Each root now has `product_catalog.py`, `test_product_catalog.py`, and an `official_catalog/README.md` source register. Existing `catalog.json` was not added to ENGINE or SERVER; the pre-existing CLOUD snapshot was preserved.
- ENGINE, SERVER and CLOUD managers expose the normalized product index. Cloud diagnostics now use the documented `slug` field for product-folder checks.
