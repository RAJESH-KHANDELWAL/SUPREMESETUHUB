# Backend Recovery

Canonical backend recovery domain. The existing infrastructure tree contains a recovery namespace and ecosystem scaffold, but no verified recovery executor is exposed yet. This package establishes the direct backend location without claiming that restore operations are available.

- Global ecosystem: `backend/recovery/global_ecosystem/global_recovery_ecosystem/`
- Existing infrastructure namespace: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/recovery/`

Recovery must validate backup identity, manifest, encryption/key availability, destination isolation, integrity checks, approval, and post-restore verification before marking a restore successful.
