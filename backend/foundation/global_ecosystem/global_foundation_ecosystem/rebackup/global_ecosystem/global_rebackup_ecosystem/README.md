# Global Rebackup Ecosystem

## Responsibility
Own secondary/repeat backup operations: replicate verified primary backups to independent destinations, track copy status, and verify secondary-copy integrity.

## Boundaries
- Consume verified backup manifests from backup.
- Keep secondary copies independent where configured.
- Do not replace primary backup creation or restore logic.
