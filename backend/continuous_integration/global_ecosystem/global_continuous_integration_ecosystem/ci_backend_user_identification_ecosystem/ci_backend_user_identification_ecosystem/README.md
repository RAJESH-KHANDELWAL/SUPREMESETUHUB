# Canonical Backend User Identification CI

This nested directory follows the category layout used by the Google CI ecosystem.

## Main entry points

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.py
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.php
```

Both main entry points delegate to the shared parent-level CI runner. Each of the 13 category folders contains its own README plus Python and PHP entry points; category entry points currently run the shared canonical test suite, rather than claiming independent category-specific assertions.

Categories: Core, API, Engine, Provider, Storage, Server, Cloud, Database, Config, Integration, Validation, Security, and Model.
