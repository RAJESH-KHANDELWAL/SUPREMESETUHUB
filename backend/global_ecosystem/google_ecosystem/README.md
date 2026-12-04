# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

This is the top-level Google ecosystem package in SUPREMESETUHUB. It maintains the provider-level product namespace index, official source registry, source-scoped snapshots, inventory manager, technical-layer mapping policy and audit roadmap.

## Package contract

- `catalog_scope.json` — machine-readable scope, boundaries, source policy, counts and verification status.
- `manager.py` — Python metadata manager and explicit source-sync entrypoint.
- `manager.php` — PHP read-only status manager.
- `test_manager.py` — root manager contract tests.
- `official_source_registry.json` — Google-owned public source registry.
- `official_catalog_manifest.json` — source-specific count semantics and current snapshot notes.
- `official_source_sync.py` — explicit, opt-in snapshot synchronizer.
- `official_inventory.py` — source inventory reader.
- `test_official_inventory.py`, `test_official_source_sync.py` — inventory and synchronizer tests.

## Seven repository-defined technical layers

CORE, API, ENGINE, SERVER, STORAGE, DATABASE and CLOUD are repository-defined mapping layers, not a taxonomy published by Google. Each product receives only the layers supported by official evidence. Do not create folders merely to inflate counts.

### Provider-level layer index packages

The following seven directories are inside this provider package. Each is a metadata/index package with its own scope, manager and tests; these are not substitutes for the canonical backend layer implementations.

- `google_core_ecosystem/`
- `google_api_ecosystem/`
- `google_database_ecosystem/`
- `google_storage_ecosystem/`
- `google_engine_ecosystem/`
- `google_server_ecosystem/`
- `google_cloud_ecosystem/`

### Canonical backend implementation paths

| Layer | Canonical implementation path | Direct child directories | Direct files |
|---|---|---:|---:|
| API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` | 158 | 14 |
| CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` | 191 | 26 |
| DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` | 65 | 3 |
| STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` | 214 | 16 |
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` | 81 | 24 |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` | 85 | 18 |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` | 22 | 21 |

These are live `main`-branch directory-entry counts captured during the 2026-12-04 repository audit. They describe repository structure only—not official Google product counts, implementation completeness or runtime capability.

The Google Cloud commercial directory separately advertises 150+ products. The repository's 188 Cloud documentation-reference entries across 14 categories are a different dataset; neither number should be substituted for the other.

## Official source policy

Google-owned primary sources are registered in `official_source_registry.json`. Each source is refreshed and counted independently. Consumer product directories, Google Cloud documentation references, commercial catalog headlines and API/version discovery records are different datasets. Never add their counts into one global Google product total.

The current Google About snapshot and Google Cloud reference snapshot are historical repository snapshots and require refresh before being treated as current. See `GOOGLE_ECOSYSTEM_MASTER_BLUEPRINT.md` and `GOOGLE_ECOSYSTEM_AUDIT_PLAN.md`.

## Four shared official catalogue files

The shared source snapshots are stored once at `google_official_data/` so that all seven layers reference the same evidence rather than maintaining divergent copies.

| File | Official source | Current evidence state |
|---|---|---|
| `google_products_directory.json` | https://about.google/products/ | 109 exact-name deduplicated displayed names across overlapping directory filters |
| `google_cloud_commercial_catalog.json` | https://cloud.google.com/products | Official 150+ headline; 79 visible named entries captured as a partial extract, not an exhaustive list |
| `google_cloud_documentation_product_list.json` | https://docs.cloud.google.com/docs/product-list | 188 documentation reference entries across 14 categories in the checked-in snapshot |
| `google_api_discovery_directory.json` | https://discovery.googleapis.com/discovery/v1/apis | Dynamic official API/version endpoint and schema registered; response payload not yet archived |

The four catalogues have different scopes and may overlap. They must not be summed. An empty API Discovery `items` array means the endpoint response has not been captured; it does not mean Google has zero APIs. Each canonical backend layer has a `google_official_data/catalogue_source_map.json` file pointing to these shared sources.

## Explicit source refresh

From repository root:

```bash
python -m backend.global_ecosystem.google_ecosystem.official_source_sync
```

Importing the module does not fetch remote sources. The sync command runs only when explicitly invoked.

## API Discovery snapshot refresh

The official API/version directory can be archived separately with:

```bash
python -m backend.global_ecosystem.google_ecosystem.google_official_data.refresh_google_api_discovery
```

This command is opt-in and retrieves Google's public Discovery endpoint. Until it is run successfully, the API catalogue remains registered but its response list is marked not captured.

## Verification boundary

The managers report repository metadata. They do not imply an authenticated Google account, live API access, deployed resources, billing configuration or infrastructure deployment. Use `OFFICIAL_VERIFIED`, `OFFICIAL_CANDIDATE`, `REPOSITORY_DEFINED` and `PENDING_VERIFICATION` precisely.
