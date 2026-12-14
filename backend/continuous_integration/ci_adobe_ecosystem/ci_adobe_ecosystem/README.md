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
