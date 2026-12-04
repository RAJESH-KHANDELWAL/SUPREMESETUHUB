# GOOGLE STORAGE ECOSYSTEM

- **Folder:** `google_storage_ecosystem/`
- **Ecosystem ID:** `GOOGLE_STORAGE_ECOSYSTEM`
- **Provider:** `GOOGLE`
- **Package type:** `STORAGE_TAXONOMY_AND_METADATA_FOUNDATION`
- **State:** Root catalog foundation; external connection is not configured.
- **Coverage:** 18 taxonomy groups and 184 category namespaces. These are repository taxonomy counts, not counts of official Google products.

## Seven-layer responsibility map
1. **CORE** — canonical product identity, taxonomy, contracts and policy.
2. **API** — verified API contracts, authentication boundaries and transport adapters.
3. **DATABASE** — database-provider and database-specific data access boundaries.
4. **STORAGE** — persistent records, objects, files, snapshots, backups and storage metadata.
5. **ENGINE** — execution, processing, dispatch and runtime operations.
6. **SERVER** — hosting, deployment, networking and operations.
7. **CLOUD** — Google Cloud product catalogue and cloud integration boundary.

These are repository-defined responsibilities, not Google's published internal architecture. The layers share product identifiers but have separate responsibilities. Storage is not the database query engine. A storage server or storage service provides durable persistence; the server infrastructure hosting it is a separate deployment concern.

## Existing root package structure
- `__init__.py` — public package export
- `ecosystem_config.py` — runtime configuration; no embedded secrets
- `ecosystem_manifest.json` — canonical root identity and readiness state
- `ecosystem_models.py` — typed category metadata model
- `ecosystem_registry.py` — thread-safe in-memory metadata registry for development/tests
- `ecosystem_service.py` — taxonomy/index/schema validation, catalog description and health contract
- `service.py` — public Google Storage catalog service
- `api/`, `models/`, `schemas/`, `taxonomy/`, `object_store/`, `php/`, `tests/` — existing supporting packages and contracts
- `local_store.py` — application-owned local JSON persistence

The exact package layout is layer-specific. Do not impose API, CORE or ENGINE files on STORAGE solely to make directory trees look identical.

## Architecture and scope
This directory is the provider-level Google storage taxonomy/catalog root. It organizes category namespaces; it is not itself a Google Drive, Google Photos or Google Cloud Storage adapter. The taxonomy is a repository classification framework and does not imply that Google offers an official product/API for every category.

Each category has a separate `google_<category>_storage_ecosystem/` child package. Category packages may own category-specific manifests, configuration, models, registry/service boundaries, API, schemas, tests and PHP metadata contracts according to actual need. Provider-specific integrations must remain inside the relevant verified child package.

## Security and integration boundary
Keep credentials, access tokens, cryptographic keys and personal file content out of this catalog. Use least privilege, data minimization, encryption, audit logging, retention controls, consent where required, age/access controls where required and jurisdictional compliance.

The root is a foundation scaffold, not a live Google storage connector. Do not mark it connected until the exact official provider product/API, authorized credentials, live health checks and end-to-end tests are verified. Upload, download, delete and synchronization operations remain disabled.
