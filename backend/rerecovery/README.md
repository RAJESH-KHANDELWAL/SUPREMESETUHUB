# Backend Rerecovery

Canonical backend re-recovery domain. This is a second-stage recovery attempt, not an automatic retry. The existing infrastructure namespace is currently a scaffold; no re-recovery execution is enabled.

- Global ecosystem: `backend/rerecovery/global_ecosystem/global_rerecovery_ecosystem/`
- Existing infrastructure namespace: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/rerecovery/`

Each attempt must have a new operation ID, immutable linkage to the original recovery, fresh authorization, preflight checks, integrity verification, audit history, and safe-stop behavior.
