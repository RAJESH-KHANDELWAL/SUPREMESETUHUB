# GLOBAL PHP ECOSYSTEM

Framework-neutral PHP runtime layer under GLOBAL ECOSYSTEM.

## Runtime

- `bootstrap.php` — entry point.
- `GlobalAlgorithmKernel.php` — deterministic PHP utility primitives.
- `google_php_ecosystem/` — offline-first Google PHP SDK readiness adapter.
- `bada_business_php_ecosystem/` — Bada Business read-only PHP catalog adapter.
- `supreme_owner_admin_profiles/` — Supreme Owner Admin PHP profile integration area.

## Foundation modules

The `php_backend_foundation_*_ecosystem/` directories provide the Backend PHP foundation module boundaries. The `php_backend_foundation_global_*_ecosystem/` directories provide their global foundation counterparts.

Each module contains a same-name PHP descriptor file with its module name, layer, scope, language, and manifest metadata.

## Infrastructure modules

The `php_backend_infrastructure_*_ecosystem/` directories provide the Backend PHP infrastructure module boundaries. The `php_backend_infrastructure_global_*_ecosystem/` directories provide their global infrastructure counterparts.

Each module contains a same-name PHP descriptor file with its module name, layer, scope, language, and manifest metadata.

## Database and engine modules

The `php_backend_database_*`, `php_backend_engine_*`, and combined database/engine directories define the Backend PHP database and engine module boundaries, including their global counterparts. Each module contains a same-name PHP descriptor with its module name, scope, language, and manifest metadata.

## Connections

The `*_connected/` directories define the directional PHP connection boundaries between Backend, Frontend, and Root at foundation, infrastructure, and global ecosystem levels. These connection directories are kept separate from the module directories.

## Bootstrap

```php
require_once __DIR__ . '/bootstrap.php';
```

Namespace: `SupremeSetuHub\\GlobalEcosystem\\PHP`

Requires PHP 8.1 or newer. No third-party package is required for the runtime kernel. Google SDK packages are optional and owned by the consuming application.
