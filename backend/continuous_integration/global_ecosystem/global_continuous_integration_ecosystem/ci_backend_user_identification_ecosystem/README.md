# Backend User Identification CI Ecosystem

The CI layout follows the nested entry-point pattern used by the Google CI ecosystem. The canonical Python/PHP entry points are under `ci_backend_user_identification_ecosystem/`; the original top-level Python/PHP files remain the shared execution engine invoked by the nested entry points.

## Canonical entry points

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.py
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.php
```

The shared suite validates the canonical implementation in `backend/authentication/global_ecosystem/global_authentication_ecosystem/user_management/global_ecosystem/global_user_management_ecosystem`, global compatibility exports, permanent `USR-` plus 16 uppercase hexadecimal IDs, and duplicate-ID protection. The nested CI contains 13 documented responsibility categories: Core, API, Engine, Provider, Storage, Server, Cloud, Database, Config, Integration, Validation, Security, and Model. Category folders currently define boundaries; the shared suite remains the actual test executor until dedicated category tests are added.
