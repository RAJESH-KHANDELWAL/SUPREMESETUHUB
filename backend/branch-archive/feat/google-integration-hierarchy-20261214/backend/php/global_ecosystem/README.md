# GLOBAL ECOSYSTEM — PHP

This directory owns the GLOBAL PHP ECOSYSTEM and its PHP ecosystem modules.

- `global_php_ecosystem/` — shared PHP runtime and kernel.
- `global_php_ecosystem/google_php_ecosystem/` — offline-first Google PHP SDK readiness adapter.
- `global_php_ecosystem/bada_business_php_ecosystem/` — Bada Business PHP catalog adapter.

Start from `global_php_ecosystem/bootstrap.php`. Individual ecosystem adapters
may expose their own bootstrap for isolated loading. Google SDK dependencies
remain optional and are managed by the consuming application.
