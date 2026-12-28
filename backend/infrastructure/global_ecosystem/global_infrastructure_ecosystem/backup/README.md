# Backup infrastructure

The backup controller and service manage backup records, including status and size.
The global ecosystem manager checks the package layout and reports whether provider
operations are enabled. Its health check does not create a backup or verify recovery.

Run the structural checks from the repository root.

```sh
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_infrastructure_ecosystem/ci_backend_global_infrastructure_domain.py backup
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_infrastructure_ecosystem/ci_backend_global_infrastructure_domain.php backup
```
