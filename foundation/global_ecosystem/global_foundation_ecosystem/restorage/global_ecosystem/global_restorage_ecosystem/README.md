# Global Re-Storage Ecosystem

## Responsibility
Own storage repair and rehydration: restore unavailable objects, rebuild storage indexes/metadata, reconcile replicas, and validate recovered content.

## Boundaries
- Coordinate with storage and recovery contracts.
- Verify integrity before marking repaired content available.
- Do not replace normal storage read/write operations.
