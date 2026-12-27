# Backend Global Database Test Ecosystem

Canonical path:
`backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_database_ecosystem/`

Purpose:
- Organize and run tests for the Backend Global Database manager and registries.
- Backend target: `backend/database/global_ecosystem/global_database_ecosystem/`
- Canonical manager coverage: `test_global_database_manager.py` in this directory.
- Canonical registry coverage: `test_global_database_registry.py` in this directory.

Test organization note:
- The manager and registry test modules have been moved into this canonical test directory.
- Imports use the absolute `backend.database.global_ecosystem.global_database_ecosystem` package path.
- Test results must be reported only after the modules are executed.
