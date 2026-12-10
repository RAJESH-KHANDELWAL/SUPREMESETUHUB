# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

This is the top-level Google ecosystem package in SUPREMESETUHUB. It maintains the provider-level product namespace index, official source registry, source-scoped snapshots, inventory manager, technical-layer mapping policy and audit roadmap.

## Canonical provider architecture

- `GOOGLE_PROVIDER_ARCHITECTURE.md` — seven-layer ownership, canonical paths, evidence rules and security boundaries.
- `provider_manifest.json` — machine-readable provider/layer map and Google-owned source registry.

The seven repository-defined layers are CORE, API, DATABASE, STORAGE, ENGINE, SERVER and CLOUD. This is the repository's technical organization, not an architecture published by Google. Each offering maps only to the layers supported by official evidence.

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

## Canonical backend implementation paths

| Layer | Canonical implementation path |
|---|---|
| CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` |
| API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` |
| DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` |
| STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` |
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` |

## Official source policy

Google-owned product directories, Google Cloud commercial catalogues, Cloud documentation references, developer product directories and API/version discovery records are different datasets and may overlap. Never add their counts into one global Google product total. Each imported record must preserve source URL, retrieval date, source scope and verification status.

## Verification boundary

The managers report repository metadata. They do not imply an authenticated Google account, live API access, deployed resources, billing configuration or infrastructure deployment.

## Central CI and test ownership

The provider-level Google ecosystem is validated by the central Google Ecosystem CI workflow rather than a standalone provider workflow.

- Canonical GitHub Actions workflow: `.github/workflows/google-ecosystem.yml`
- Mirrored workflow definitions: `.github/workflow/test_google_ecosystem.yml`, `workflow/test_google_ecosystem.yml`, and `backend/workflow/test_google_ecosystem.yml`
- Root CI runner: `continuous_integration/ci_google_ecosystem/`
- Backend mirror CI runner: `backend/continuous_integration/ci_google_ecosystem/`
- Provider contract, official inventory and source-sync tests remain beside the provider package and are executed by the central runner.

Both CI runners are kept byte-for-byte mirrored. The workflow runs the root and backend entrypoints and checks the mirror copies.
