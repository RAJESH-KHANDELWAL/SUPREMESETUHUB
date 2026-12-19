# Backend Backup

Canonical backend entry point for backup operations. The implementation remains in the existing infrastructure backup service and is re-exported here; this avoids a second backup database or competing implementation.

- Service: `backend/backup/service.py`
- Controller: `backend/backup/controller.py`
- Global ecosystem: `backend/backup/global_ecosystem/global_backup_ecosystem/`
- Existing implementation: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/backup/`

Backup metadata status is not proof that a physical backup file exists. Provider execution, integrity verification, encryption-key management, and restore drills must be verified separately.
