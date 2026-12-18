# GOOGLE CORE ECOSYSTEM CI

Canonical Python and PHP entry points for Google CORE validation.

Run from the repository root:

```bash
python ci_google_ecosystem/ci_google_core_ecosystem/ci_google_core_ecosystem.py
php ci_google_ecosystem/ci_google_core_ecosystem/ci_google_core_ecosystem.php
python backend/ci_google_ecosystem/ci_google_core_ecosystem/ci_google_core_ecosystem.py
php backend/ci_google_ecosystem/ci_google_core_ecosystem/ci_google_core_ecosystem.php
```

Root entry points delegate to the backend implementation. Validation covers local repository tests and contracts; it does not claim live Google service connectivity.
