# GOOGLE ENGINE ECOSYSTEM

**Parent:** GLOBAL ENGINE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Responsibility

This layer owns provider-specific execution and processing boundaries: operation dispatch, runtime lifecycle, job execution, query execution, transaction coordination, indexing/compute orchestration and database-engine adapters where an official or independently implemented engine is actually present. A catalog entry does not prove that a Google service is enabled, connected or executable.

## Four-layer architecture

1. **GOOGLE CORE ECOSYSTEM** — canonical product identity, shared domain taxonomy, capabilities, contracts and policy.
2. **GOOGLE API ECOSYSTEM** — verified external API contracts, authentication boundaries, SDK/client adapters and HTTP transport.
3. **GOOGLE ENGINE ECOSYSTEM** — execution, processing and database-engine/runtime operations.
4. **GOOGLE STORAGE ECOSYSTEM** — persistence boundaries for records, objects, files, snapshots, backups and storage metadata.

The four layers are complementary, not a strict one-way call chain. They must use stable product identifiers and explicit contracts. Do not duplicate Core identity in Engine, do not put API credentials in Core, and do not treat storage metadata as proof of a live storage connection.

## Product structure

Product-specific Engine packages remain direct children of this provider root and use the established `google_<product_slug>_engine_ecosystem/` naming pattern. Preserve existing product folders and import paths. Add execution adapters only when their operation, configuration, dependencies and tests are defined.

## Database and storage boundary

- **Engine/database engine:** query planning/execution, transactions, indexing, compute and runtime coordination.
- **Storage:** durable persistence, object/file storage, database files, snapshots, backups, replication targets and retention metadata.
- **Server:** the hosting/runtime infrastructure that operates these services; it is not interchangeable with the storage layer. Server deployment and operations must be explicitly represented rather than silently classified as storage.

## Readiness and safety

Keep credentials and secrets outside the catalog. Distinguish catalogued, configured, authenticated, reachable and operational states. Do not claim live connectivity or invent Google product capabilities, APIs, database engines or service entitlements. Add offline tests for metadata and contract behavior; integration tests require an explicitly configured environment.


## Provider manager

- `manager.py` — local engine catalog and dispatch-boundary manager; preserves the legacy `EcosystemEngineManager` import name.
- `manager.php` — PHP metadata facade for the same provider-level Engine boundary.
- `test_manager.py` — offline checks for catalog alignment and non-live execution status.

The manager does not execute remote Google workloads or assert that a Google service is connected.
