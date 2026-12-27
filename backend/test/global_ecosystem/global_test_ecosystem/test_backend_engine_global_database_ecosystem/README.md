# Backend Engine Global Database Test Ecosystem

Canonical path:
`backend/test/global_ecosystem/global_test_ecosystem/test_backend_engine_global_database_ecosystem/`

Purpose:
- Organize tests for the Backend Engine Global Database orchestration boundary.
- Backend target: `backend/engine/global_ecosystem/global_engine_ecosystem/database/global_ecosystem/global_database_ecosystem/manager.py`
- Related domain manager: `backend/engine/global_ecosystem/global_engine_ecosystem/database/manager.py`
- Canonical executable coverage: `test_backend_engine_global_database_ecosystem.py` in this directory.
- The tests cover provider discovery, non-connecting provider resolution, unknown-provider handling, structural health, and domain-manager exposure.

Test organization note:
- The Engine-owned Database Global Ecosystem test module has been moved into this canonical test directory.
- Imports use absolute `backend.engine.global_ecosystem.global_engine_ecosystem.database` package paths.
- Test results must be reported only after the module is executed.
