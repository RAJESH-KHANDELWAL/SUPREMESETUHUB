# DATABASE → ENGINE Global Ecosystem

This package is the Engine integration boundary located under the canonical
Backend Database Global Database Ecosystem.

## Ownership

- `backend/database/` owns database persistence, provider catalogs, schemas, and provider adapter definitions.
- `backend/engine/` owns orchestration and execution coordination.
- This package validates and exposes the boundary; it does not duplicate persistence code, store credentials, open connections, or run migrations.

## Entry points

- `manager.py` — structural integration status and health checks.
- `get_engine_database_manager()` — lazy access to the Engine-owned Database Global Ecosystem manager.

All status checks are structural. They do not claim live database connectivity
or successful runtime execution.
