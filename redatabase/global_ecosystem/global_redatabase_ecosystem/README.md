# Global Re-Database Ecosystem

## Responsibility
Own database replication repair: replica rebuild coordination, database re-seeding, consistency comparison, and controlled re-synchronization after database faults.

## Boundaries
- Coordinate with database and sync contracts.
- Validate consistency before promoting or replacing a replica.
- Do not duplicate the primary database access layer.
