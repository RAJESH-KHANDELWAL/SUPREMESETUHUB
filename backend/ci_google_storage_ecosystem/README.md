# GOOGLE STORAGE CI

Standalone Google STORAGE CI entry points are mirrored in two locations:

- `ci_google_storage_ecosystem/`
- `backend/ci_google_storage_ecosystem/`

## Run the complete validation

From the repository root:

```bash
php ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
php backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php
```

Each PHP entry point runs the Python regression/catalog checks and recursively lints every PHP file under:

`backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/`

## Python-only validation

```bash
python ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
python backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py
```

The Python runner verifies mirrored CI files, runs the Google STORAGE catalog, metadata, registry and local persistence tests, compiles the STORAGE Python tree, validates the manifest/category/taxonomy JSON, and checks that the local catalog does not claim a live external provider connection.

Install the test dependency when needed with `--install-deps`.

## Scope and connectivity boundary

This CI validates repository code and offline contracts. It does not authenticate to Google Drive or Google Cloud Storage, create cloud resources, or prove live provider connectivity. Provider adapters remain unconfigured unless implemented and independently verified. Never put credentials or tokens in source files, catalogs, tests, or CI logs.

A non-zero exit code indicates a failed validation step.

 
## Google Provider STORAGE official-data contract

The Python regression runner includes `google_provider_storage_ecosystem/test_provider_storage.py`. The PHP runner executes `google_provider_storage_ecosystem/test_provider_storage.php` and recursively lints its PHP manager. The provider source register contains only Google-owned official storage documentation and API references; GitHub, CI, runner, workflow and local-system metadata are excluded from provider data.
