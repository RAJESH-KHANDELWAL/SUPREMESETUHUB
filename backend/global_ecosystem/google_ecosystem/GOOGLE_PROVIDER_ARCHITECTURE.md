# GOOGLE PROVIDER — SIX-LAYER ARCHITECTURE

**Canonical provider root:** `backend/global_ecosystem/google_ecosystem/`  
**Provider identity:** Google  
**Branch baseline:** `main`  
**Architecture version:** 1.0.0

## 1. Provider-first hierarchy

The hierarchy is intentionally provider-first:

1. **GOOGLE** — provider identity and global namespace.
2. **GOOGLE OFFICIAL OFFERINGS** — source-attributed products, services, platforms, developer products, Cloud products and published APIs that Google actually documents.
3. **Six independent technical layers** — CORE, API, ENGINE, STORAGE, DATABASE and SERVER.
4. **GOOGLE ECOSYSTEM** — cross-layer relationships, product composition, integrations, dependencies, lifecycle and operational governance.

The order is a navigation and classification order, not a mandatory linear request pipeline.

## 2. Official offering sources and source-of-record rules

The repository's local 129-entry runtime catalog is an application inventory snapshot, not a claim that Google has exactly 129 current offerings or that it is exhaustive. Keep that local inventory as a compatibility source until it is reconciled item-by-item with the official catalogues below.

Primary Google-owned sources:
- Google products: https://about.google/products/
- Google Cloud products: https://cloud.google.com/products
- Google Cloud product documentation index: https://docs.cloud.google.com/docs/product-list
- Google developer products: https://developers.google.com/products
- Google API Discovery Directory: https://www.googleapis.com/discovery/v1/apis
- Google Workspace developer products: https://developers.google.com/workspace/products

Each imported offering must retain its source URL, source retrieval date, official display name, product/service type, lifecycle status when documented, geography/eligibility caveats when documented, and verification status. Similar names do not prove that two entries are the same product. A product listing does not prove a public API, API entitlement, project enablement, live connectivity, or availability in every country.

Use distinct statuses such as `OFFICIAL_SOURCE_LISTED`, `OFFICIAL_API_DIRECTORY_LISTED`, `PRODUCT_INFORMATION_ONLY`, `LIMITED_OR_ELIGIBILITY_GATED`, `LEGACY_OR_DISCONTINUED`, and `NOT_YET_VERIFIED`. Do not invent endpoints, OAuth scopes, quotas, prices, regions or capabilities.

## 3. Six layer ownership

| Order | Layer | Canonical root | Owns |
|---|---|---|---|
| 1 | CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` | Provider/product identity, canonical IDs, domain taxonomy, capability declarations, contracts, policy and lifecycle metadata |
| 2 | API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` | Official API discovery, API contracts, auth boundaries, scopes, SDK/client adapters, transport, request/response normalization, quotas and API errors |
| 3 | ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` | Execution, compute, job scheduling, processing, dispatch, query execution, transaction coordination and runtime operations |
| 4 | STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` | Durable objects/files/blocks, snapshots, backups, replication targets, retention and storage metadata |
| 5 | DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` | Data models, schemas, repositories, queries, indexes, transactions, migrations, consistency and database-provider metadata |
| 6 | SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_server_ecosystem/` | Hosting and infrastructure nodes, OS/runtime, deployment, networking, process lifecycle, health, scaling, availability and server operations |

### Boundary rules

- CORE is the identity and policy authority; it does not make remote API calls.
- API describes and invokes documented interfaces; API presence is not proof of authorization or successful connectivity.
- ENGINE executes configured work; a catalog entry is not an executable handler.
- STORAGE owns durable bytes/objects/files and retention; it is not a database query engine.
- DATABASE owns logical data structures and database behavior; physical persistence may be provided by a storage subsystem.
- SERVER owns the host/runtime/infrastructure lifecycle; it is not interchangeable with ENGINE, STORAGE or DATABASE.
- Each layer may interact with another only through explicit contracts and composition wiring. The six layers are peers with distinct ownership, not six copies of a product catalogue.

## 4. Product-to-layer mapping

A Google offering is mapped only to the layers it actually uses or exposes. Not every offering requires all six layers.

Examples:
- Gmail: CORE identity; Gmail API where documented; ENGINE only for configured workflows; STORAGE/DATABASE only for application-owned message metadata or permitted data; SERVER only for the application's hosting.
- Google Cloud Storage: CORE product identity; Storage API; storage semantics; SERVER infrastructure only where the deployment model requires it.
- Cloud SQL / Spanner / Bigtable / Firestore: CORE identity; documented API surface; DATABASE behavior; STORAGE implementation boundary; ENGINE for configured processing; SERVER only for hosting/operations that the application owns.
- Compute Engine / GKE / Cloud Run / App Engine: CORE identity; relevant APIs; ENGINE/runtime operations; SERVER provisioning/health/deployment boundaries; STORAGE and DATABASE only where separately used.

These are classification examples, not claims that this repository currently connects to those Google services.

## 5. India and global coverage

Keep availability as source-backed metadata, not assumptions. Record country/region, service location, language, billing currency, legal eligibility, account type, product edition, data residency and feature restrictions separately when official sources document them. India availability must not be inferred from worldwide marketing pages. Global availability must not be inferred from a product's existence.

## 6. Security and lifecycle

- Never commit OAuth secrets, service-account private keys, access tokens or customer data.
- Apply least privilege, consent, tenant isolation, audit logging and data minimization.
- Separate product existence, API publication, project enablement, authorization, configuration, reachability and operational health.
- Track launch, preview, GA, deprecated, shutdown and migration dates only when supported by official evidence.
- Keep adult/sexual-health or other subject taxonomies separate from Google product claims; a content category is not a Google offering.

## 7. Completion and validation

This architecture document defines the ownership model and repository paths. It does not claim that every Google offering has been exhaustively inventoried or that any live Google integration is configured. CI/local tests must be run before marking implementation as validated.
