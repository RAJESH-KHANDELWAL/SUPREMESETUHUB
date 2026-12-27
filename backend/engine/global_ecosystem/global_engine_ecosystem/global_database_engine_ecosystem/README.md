# Backend Engine — Global Database Engine Ecosystem

This directory owns the Backend Engine execution boundary for database providers.

## Location and ownership

- Engine ecosystem path: `backend/engine/global_ecosystem/global_engine_ecosystem/global_database_engine_ecosystem/`
- Main database implementation and canonical persistence remain in `backend/database/`.
- Foundation owns database contracts, schema standards, and transaction requirements.
- Infrastructure owns database connectivity adapters, operational health, and approved database operations.
- Engine owns provider catalogues, provider-specific execution adapters, and engine registration.

## Existing components

- `catalog.py`: database provider and child-ecosystem catalogue.
- `engine.py`: configurable provider execution boundary.
- `manager.py`: ecosystem registry and status manager.
- `models.py`: engine descriptors and execution records.
- `registry.py`: thread-safe engine registry.
- `sqlite_database_engine_ecosystem/`: SQLite provider execution boundary.
- Provider-specific child directories: integrations for database vendors and database categories.

## Safety and boundaries

- This ecosystem does not create a second canonical application database.
- It must not own or relocate the persistent database file.
- Provider execution must use approved Backend Database and Infrastructure interfaces.
- Unsupported providers must remain unconfigured; do not report them as operational.
- Destructive database operations require explicit authorization and approval.

Status: ecosystem structure documented; provider runtime integration requires separate verification.
