# Root Foundation: database

This directory defines the repository-level Foundation contract for the database ecosystem.

- Repository scope: shared database standards, interfaces, conventions, and ownership boundaries.
- Backend scope: Backend Foundation integration belongs in `backend/foundation/global_ecosystem/global_foundation_ecosystem/database/`.
- Global scope: shared Foundation contracts belong in this directory and its dedicated `global_ecosystem/global_database_ecosystem/` subtree.
- Infrastructure counterpart: `infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/`.
- CI and tests: use existing component-specific CI, Python, PHP, and workflow entry points; do not create duplicate runners.

Status: contract and structure documentation; implementation must be verified separately.
