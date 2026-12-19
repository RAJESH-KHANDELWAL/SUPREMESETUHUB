# Backend Rebackup

The metadata planner remains available through the infrastructure service. Physical secondary copies are exposed by `backend/rebackup/artifact_service.py`.

Use `RebackupArtifactService.create_secondary_copy(backup_id, target_storage_id)`. It verifies the source artifact and manifest, requires a registered ACTIVE/READY target storage, refuses to overwrite an existing replica, copies the artifact and manifest, and checks the copied SHA-256 digest.

This adapter currently uses the configured local `SUPREME_BACKUP_ROOT`; it does not prove that the target is a separate machine, region, account, or provider. Do not describe local replicas as off-site disaster recovery.
