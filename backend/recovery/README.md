# Backend Recovery

Recovery is exposed by `backend/recovery/service.py` and the global ecosystem manager.

Use `RecoveryService.restore_to_new_location(backup_id, destination)`. It verifies the source artifact and manifest, copies only to a new isolated destination, checks the SHA-256 digest and SQLite integrity, and records a recovery operation. It refuses to overwrite an existing destination, the live database, or a location inside the backup root.

This is a verified database-file recovery copy, not an automatic production cutover. Application-level validation, approval workflow, permissions, and operator-controlled cutover remain deployment responsibilities.
