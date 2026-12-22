# Adobe Ecosystem CI

Canonical backend CI entry point for Adobe provider suites.

## Current audited suites

- Core: `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/`
- API: `backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/`
- Storage: `backend/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem/`

The runner discovers Python contract tests from these existing suites. It does not infer that a product folder means a working integration.

## Python

```bash
python backend/continuous_integration/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py all
```

Run one suite with `core`, `api`, or `storage`.

## PHP

```bash
php backend/continuous_integration/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php all
```

PHP validation lints Adobe PHP files and runs the existing Adobe Core PHP contract test. No credentials or live Adobe service calls are required.

## Scope

This is the first CI foundation. Additional Adobe domains (Engine, Provider, Server, Cloud, Config, Integration, DNS, Monitoring, Model, Database) must be added only after their canonical backend implementation and tests exist. Root CI entry points delegate to this backend implementation.

## Adobe official-data authority

Adobe facts must be sourced from first-party Adobe documentation and Adobe Developer Console surfaces only. The canonical source allowlist and provenance requirements are maintained at:

- `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/adobe_official_data_sources.json`
- `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/official_source_registry.py`

GitHub is used only for source-code hosting, reviews and CI. GitHub repositories, mirrors, third-party catalogs, and unverified local folder names are not authoritative evidence for Adobe products, APIs, SDKs, entitlements, status, or capabilities.

Every future ingested record must retain its Adobe source ID and URL, UTC retrieval time, available source version/update time, verification status, and applicable access/license requirement. Organization-specific Developer Console projects, credentials and entitlements remain unverified until access is explicitly authorized and an Adobe-owned source confirms them. No live Adobe connectivity is claimed by this offline registry.
