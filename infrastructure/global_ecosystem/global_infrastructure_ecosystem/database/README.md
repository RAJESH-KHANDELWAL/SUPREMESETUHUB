# Backend Foundation: database

This directory defines the repository-level infrastructure contract for the database ecosystem.

- Repository scope: shared interfaces, conventions, and integration boundaries.
- Backend scope: implementation belongs in the matching `backend/infrastructure/database/` directory.
- Global scope: shared global components belong in `infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/` and the matching backend global infrastructure path.
- CI and tests: use the existing component-specific CI, Python, PHP, and workflow entry points; do not create duplicate runners.

Status: structure documentation; implementation must be verified separately.
