# Global Re-Recovery Ecosystem

## Responsibility
Own recovery retry and recovery-of-recovery procedures when an initial restore is incomplete or fails: retry plans, checkpoints, rollback coordination, and safe continuation.

## Boundaries
- Operate on recovery incidents and checkpoints.
- Validate before repeating destructive restore steps.
- Do not replace the standard recovery workflow.
