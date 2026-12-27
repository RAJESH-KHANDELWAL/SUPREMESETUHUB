# Backend Database Test Ecosystem

Canonical path:
`backend/test/global_ecosystem/global_test_ecosystem/test_backend_database_ecosystem/`

Purpose:
- Organize tests for the Backend Database service and controller.
- Backend targets: `backend/database/service.py` and `backend/database/controller.py`
- Canonical executable coverage: `test_database_service.py` in this directory.
- Coverage includes parameterized queries, batch operations, transaction rollback, controller lifecycle, and database path configuration.

Test organization note:
- The service test module has been moved from `backend/test/test_database_service.py` into this canonical directory.
- Imports use absolute `backend.database` package paths.
- Test results must be reported only after the module is executed.
