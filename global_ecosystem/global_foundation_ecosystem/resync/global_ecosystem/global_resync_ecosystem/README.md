# Global Re-Sync Ecosystem

## Responsibility
Own synchronization repair and re-baselining: resume interrupted sync jobs, reconcile drift, rebuild checkpoints, and validate convergence after failures.

## Boundaries
- Operate on sync state and checkpoints.
- Validate conflicts and integrity before corrective changes.
- Do not replace the normal sync engine.
