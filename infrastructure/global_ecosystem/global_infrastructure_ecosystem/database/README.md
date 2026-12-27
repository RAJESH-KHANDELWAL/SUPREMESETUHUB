# Root Infrastructure: database

This directory defines the repository-level Infrastructure contract for the database ecosystem.

- Repository scope: database execution interfaces, conventions, and operational boundaries under approved Foundation contracts.
- Backend scope: Backend Infrastructure adapters belong in `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/`.
- Global scope: shared Infrastructure components belong in this directory and its dedicated `global_ecosystem/global_database_ecosystem/` subtree.
- Foundation counterpart: `foundation/global_ecosystem/global_foundation_ecosystem/database/`.
- CI and tests: use existing component-specific CI, Python, PHP, and workflow entry points; do not create duplicate runners.

Status: contract and structure documentation; implementation must be verified separately.
