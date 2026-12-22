# Backend Rerecovery

Second-stage recovery is exposed by `backend/rerecovery/service.py` and the global ecosystem manager.

Use `RerecoveryService.restore_again(backup_id, parent_recovery_id, destination)`. It requires an existing recovery operation linked to the same source backup, creates a new operation ID, verifies the backup again, and writes to a new isolated destination without overwriting the prior restore or live database.

This is not an automatic retry or production cutover. Fresh authorization, operator approval, and application-level validation must be supplied by the deployment.
