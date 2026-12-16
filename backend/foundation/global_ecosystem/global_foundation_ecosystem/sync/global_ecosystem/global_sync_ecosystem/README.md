# Global Sync Ecosystem

## Responsibility
Own normal data synchronization: sync contracts, change detection, conflict handling, checkpoints, and cross-system synchronization status.

## Boundaries
- Define source/target direction and conflict policy explicitly.
- Database-specific replica repair belongs in redatabase.
- Do not confuse synchronization with backup or archive retention.
