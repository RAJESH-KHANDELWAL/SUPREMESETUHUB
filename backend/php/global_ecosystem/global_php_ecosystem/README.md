# GLOBAL PHP ECOSYSTEM

Framework-neutral PHP runtime layer under GLOBAL ECOSYSTEM.

## Structure

- `bootstrap.php` — entry point.
- `GlobalAlgorithmKernel.php` — deterministic PHP utility primitives.
- `google_php_ecosystem/` — offline-first Google PHP SDK readiness adapter.
- `bada_business_php_ecosystem/` — Bada Business read-only PHP catalog adapter.

## Bootstrap

```php
require_once __DIR__ . '/bootstrap.php';
```

Namespace: `SupremeSetuHub\\GlobalEcosystem\\PHP`

Requires PHP 8.1 or newer. No third-party package is required for the runtime kernel. Google SDK packages are optional and owned by the consuming application.
