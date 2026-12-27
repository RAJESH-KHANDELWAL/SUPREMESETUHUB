# Backend Foundation: database

This directory contains the Backend Foundation adapter and enforcement boundary for the canonical Root Foundation database contract.

- Root contract: `foundation/global_ecosystem/global_foundation_ecosystem/database/`.
- Backend scope: implement and validate backend-specific schema, integrity, transaction, data-classification, and migration-acceptance requirements.
- Infrastructure counterpart: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/`.
- Canonical engine and persistence: remain in the designated `backend.database` implementation.
- Health checks: read-only service health checks belong to Backend Infrastructure.
- CI and tests: use existing component-specific CI, Python, PHP, and workflow entry points; do not create duplicate runners.

Status: contract and integration scaffold; runtime behavior and database operations require separate validation.
