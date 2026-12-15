# Google Seven-Layer Ecosystem — Verified Repository Standard

Updated: 2026-12-04

## Purpose and authority

This document defines the repository's layer boundaries and records a verified structural comparison. These seven layer names are repository architecture choices; they are **not** Google's published internal architecture taxonomy.

Google's public product directory is an identity/source reference, not proof that a product has an API, database, storage, engine or server implementation. Google lists products across consumer, business and developer categories, and availability can vary by country. See:
- https://about.google/products/
- https://developers.google.com/products

## Canonical roots and responsibilities

| Layer | Canonical root | Repository responsibility |
|---|---|---|
| CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` | Canonical product identity, offering inventory, domains, contracts, policy and orchestration metadata |
| API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` | Product API status, verified API contracts, OAuth/authentication boundaries, clients, endpoints and transport |
| DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` | Database-provider/product data adapters and database-specific persistence/query boundaries; current Google-specific root is comparatively lean |
| STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` | Storage taxonomy, records, objects, local persistence, snapshots and storage metadata; custom taxonomy is not automatically Google's official product taxonomy |
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` | Repository-defined execution, processing, dispatch and runtime boundary |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` | Repository-defined hosting, deployment, networking and operations boundary |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` | Google Cloud documentation/product reference catalogue and cloud integration boundary |

These are separate responsibility boundaries, not seven copies of one package and not a mandatory linear request sequence.

## Verified root-level observations

The GitHub `main` branch root listing was inspected on 2026-12-04. The counts below are **all immediate child directories/files**, not counts of official Google products.

| Layer | Immediate child directories | Immediate child files |
|---|---:|---:|
| API | 158 | 14 |
| CORE | 191 | 26 |
| DATABASE | 65 | 2 |
| STORAGE | 214 | 16 |
| ENGINE | 81 | 24 |
| SERVER | 85 | 18 |
| CLOUD | 22 | 21 |

Directory totals include product namespaces, shared support folders, categories and technical subdirectories. They must not be presented as Google product counts.

### Layer-specific root patterns observed

- **API:** `client.py`, `transport.py`, `authentication/`, `endpoints/`, `google_api_ecosystem.py`, `product_catalog.py`, provider manager and tests.
- **CORE:** `catalog.py`, `contracts.py`, `domain_catalog.py`, `domain_runtime.py`, `orchestrator.py`, `policy.py`, `runtime.py`, `service.py`, registry and tests.
- **DATABASE:** Google-specific root currently exposes `__init__.py` and `service.py`; product folders are leaner. Do not fabricate a full CORE-like runtime at this root without a separately approved database design.
- **STORAGE:** `local_store.py`, `ecosystem_config.py`, `ecosystem_manifest.json`, `ecosystem_models.py`, `ecosystem_registry.py`, `ecosystem_service.py`, `taxonomy/`, `schemas/`, `models/`, `object_store/`, `api/`, `php/` and tests.
- **ENGINE:** engine/runtime/dispatch/registry/orchestration-oriented modules plus product namespace index and catalog accessors.
- **SERVER:** deployment/networking/operations/observability/security-oriented modules plus product namespace index and catalog accessors.
- **CLOUD:** existing `catalog.json`, `catalog.py`, `product_ecosystem_index.json`, category directories, contracts, billing, compliance, deployment, networking, observability, operations, policies and tests.

Do not impose one identical root-file checklist on all seven layers.

## Representative product comparison: Gmail

The Gmail product folder was inspected in each available layer. This is a representative sample, not an exhaustive product audit.

| Layer | Observed Gmail package pattern | Evidence boundary |
|---|---|---|
| API | README, `catalog_scope.json`, Python/PHP managers, service and manager test | Service contains Gmail OAuth/API adapter code; live connection is not implied |
| CORE | identity, authentication/capabilities/docs/events/lifecycle/models/schemas/security/services folders, config/manifest, managers and tests | Core service delegates to shared Core service; not an API transport implementation |
| DATABASE | `.gitkeep`, README, `catalog_scope.json`, Python/PHP managers and test | README says detailed database mapping is not verified; no real database implementation established by this sample |
| STORAGE | API/models/PHP/schemas/tests folders plus config/manifest/models/registry/service files | Service explicitly identifies a foundation scaffold and disabled provider I/O |
| ENGINE | `domains/`, `engine.py`, managers and test | Configurable handler boundary; not proof of Google internal engine execution |
| SERVER | `domains/`, managers and test, README | README says detailed server mapping is not verified |
| CLOUD | Cloud-wide catalog and category/product-reference hierarchy | Not a Gmail-specific Cloud runtime package |

## Existing indexes and their correct interpretation

- ENGINE index: 64 repository product namespace folders. Name matching to the CORE public-directory snapshot is identity matching only. Technical mapping remains unverified.
- SERVER index: 66 repository product namespace folders. Name matching is not proof of dedicated Google server products. Technical mapping remains unverified.
- CLOUD catalogue: 188 documentation-reference entries across 14 categories in the existing source snapshot. This is not equivalent to 188 separately billable commercial products. Google's commercial directory uses a separate rounded "150+" headline.
- CORE public directory snapshot and other layer indexes are repository snapshots with their own retrieval dates. Never imply that one snapshot is a complete, timeless or exhaustive Google universe.
- API, CORE, DATABASE and STORAGE inventories must be reconciled by stable product identity and explicit evidence, not by forcing equal folder counts.

## Required product-level evidence fields

For each product mapping, retain where applicable:
- canonical product name and stable product ID;
- layer-specific package path;
- Google-owned source URL and source title;
- evidence type (official product listing, API documentation, technical architecture, or repository-defined mapping);
- retrieval/verification date;
- mapping status: `OFFICIAL_VERIFIED`, `OFFICIAL_CANDIDATE`, `REPOSITORY_DEFINED`, or `PENDING_VERIFICATION`;
- implementation status (metadata only, scaffold, partial adapter, tested implementation);
- live connection status, kept separate from catalogue presence.

A product appearing in Google's public product directory does not prove it has a public API, a dedicated database, a dedicated storage engine, a standalone server product or a documented internal engine.

## Package and implementation rules

1. Preserve each layer's existing architecture and import paths.
2. Do not copy CORE's package structure into API, DATABASE, STORAGE, ENGINE, SERVER or CLOUD.
3. Do not create placeholder files merely to make folder counts equal.
4. Keep product-specific code inside the correct layer and shared concerns in that layer's existing root modules.
5. Do not label README-only folders or empty scaffolds as implemented capabilities.
6. Keep Google official facts separate from repository-defined architecture.
7. Keep Python/PHP parity only where both interfaces are part of that layer's established contract.
8. Preserve existing files; destructive cleanup requires explicit review and approval.

## Validation and safety status

The audit in this document verifies GitHub paths and selected file contents only. It does **not** report that all Python/PHP tests were executed. Run CI or the repository's documented test commands before declaring test success.

Managers/catalogues are local metadata unless a package explicitly documents and verifies an authorized integration. Do not claim OAuth authorization, API availability, live provider connectivity, billing, cloud provisioning, deployment or remote workload execution without corresponding runtime evidence.

## Known follow-up audit work

- Exhaustively compare product IDs and package paths across all seven layers.
- Inspect every product package for missing/empty files and contradictory readiness claims.
- Validate official-source mappings per product, API and technical capability.
- Inspect DATABASE's provider-level architecture before proposing any root expansion.
- Separate STORAGE's custom taxonomy namespaces from verified Google products.
- Run automated tests and record actual outcomes.
