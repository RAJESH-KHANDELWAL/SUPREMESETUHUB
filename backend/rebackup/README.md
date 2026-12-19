# Backend Rebackup

Canonical backend entry point for secondary-copy planning. It reuses the existing infrastructure RebackupService. Current capability is metadata-only planning: no bytes are copied and no storage provider operation is executed. A plan must never be described as a completed secondary backup.

- Service: `backend/rebackup/service.py`
- Controller: `backend/rebackup/controller.py`
- Global ecosystem: `backend/rebackup/global_ecosystem/global_rebackup_ecosystem/`
- Existing implementation: `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/rebackup/`
