# Backend Infrastructure: database

This directory contains Backend Infrastructure adapters and read-only health-check integration for the canonical Root Infrastructure database contract.

- Root contract: `infrastructure/global_ecosystem/global_infrastructure_ecosystem/database/`.
- Backend scope: provide typed health reports and operational adapters for configured database services.
- Foundation counterpart: `backend/foundation/global_ecosystem/global_foundation_ecosystem/database/`.
- Canonical engine, connection ownership, and persistence: remain in `backend.database`.
- Schema and data contracts: owned by Root Foundation and implemented through Backend Foundation.
- Health checks: must remain read-only; network checks are opt-in and must not create or mutate database contents.
- CI and tests: use existing component-specific CI, Python, PHP, and workflow entry points; do not create duplicate runners.

Status: read-only adapter scaffold; runtime behavior and actual provider connectivity require separate validation.
