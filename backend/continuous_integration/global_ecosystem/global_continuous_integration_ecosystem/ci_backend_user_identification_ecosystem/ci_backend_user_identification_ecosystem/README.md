# Canonical Backend User Identification CI

This is the nested canonical CI entry-point directory, matching the nested entry-point layout used by the Google CI ecosystem. The parent-level Python and PHP files remain compatibility launchers.

Run from repository root:

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.py
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.php
```

The shared suite checks the canonical backend user service, permanent `USR-` plus 16 uppercase hexadecimal IDs, and duplicate-ID protection. Category folders define responsibility boundaries; they are not represented as independent test suites until separate tests exist.
