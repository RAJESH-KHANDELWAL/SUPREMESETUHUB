# SUPREMESETUHUB Recovery and Disaster-Recovery System

## 1. Objective

Recover the SUPREMESETUHUB platform after accidental deletion, bad deployment, corrupted code, compromised credentials, database failure, storage loss, or provider outage.

MAIN remains the canonical source of truth during normal operation. Recovery points are read-only evidence until an operator selects one and approves restoration. No scheduled job may automatically force-push, reset, or overwrite MAIN.

## 2. Recovery principles

- **Known-good first:** select the newest recovery point that passed all verification gates before the incident.
- **Independent copy:** do not rely only on the same GitHub repository/account that may be affected by the incident.
- **Restore elsewhere first:** validate in an isolated target before production restoration.
- **No secret recovery from Git:** credentials, API keys, salts, and private keys must be rotated/reissued from their authorized provider or secret manager.
- **No destructive automation:** production database replacement, DNS changes, force pushes, branch deletion, and Hostinger deployment require explicit approval.
- **Evidence:** record incident ID, selected commit, backup artifact, checksums, restore operator, validation results, and final approval.

## 3. Recovery ownership

| Component | Responsibility |
|---|---|
| RECOVERY | Incident coordination, recovery-point selection, ordered restoration |
| RERECOVERY | Verify backup integrity, rehearse restoration, compare recovered state |
| RESTORE | Execute approved restore to the named target |
| REBACKUP | Create a fresh protected point before risky recovery operations |
| REDATABASE | Validate and restore the independent database copy |
| RESTORAGE | Retrieve and validate independent storage/media copies |
| BACKUP | Supply repository bundle, source archive, manifest, and checksums |

These responsibilities must remain separately identifiable in code, logs, and documentation. They do not imply that each module or workflow is already implemented.

## 4. Recovery point selection

Before restoration:
1. Declare incident and freeze unrelated deployments/migrations.
2. Identify last known-good time and MAIN commit SHA before the incident.
3. List available GitHub artifacts and independent storage copies.
4. Verify artifact retention/availability, manifest, and SHA-256 checksums.
5. Verify Git bundle using `git bundle verify`.
6. Check ref inventory, tags, LFS objects, submodules, database dump, and media scope.
7. Reject any recovery point with missing or failed verification.
8. Record selected recovery point and obtain production-restore approval.

Never choose a backup solely because it is the newest. A corrupted or compromised state may have been captured by later runs.

## 5. Restore sequence

### Phase A — Isolated repository restore
- Retrieve the verified Git bundle and source archive.
- Verify SHA-256 before extraction.
- Restore into an isolated directory/repository, not over MAIN.
- Inspect branches, tags, and expected MAIN commit.
- Fetch or restore required LFS objects and submodules from their own verified sources.
- Run repository validation, syntax checks, and applicable test suites.

### Phase B — Application and infrastructure
- Reconstruct deployment configuration from reviewed source and provider settings.
- Recreate secrets through the authorized secret-management/provider interface; rotate credentials if compromise is suspected.
- Restore DNS, hosting, certificates, and external integrations only after verifying the target.
- Keep production traffic unchanged until the recovered application passes validation.

### Phase C — Database
- Identify the matching database recovery point and its timestamp.
- Verify dump checksum, database engine/version compatibility, schema, and migration state.
- Restore into a separate database first.
- Run integrity checks and application-level read/write smoke tests.
- Confirm the database and code versions are compatible.
- Production database replacement requires explicit approval and a pre-restore snapshot.

### Phase D — Media and object storage
- Retrieve uploads/media from independent versioned storage.
- Verify checksums, object counts, paths, permissions, and references.
- Restore to a staging prefix/bucket first.
- Do not delete or overwrite existing production media during validation.

### Phase E — Cutover and post-restore
- Obtain explicit production cutover approval.
- Apply the tested code, database, and media recovery as one coordinated release.
- Run health checks, authentication, key API, WordPress, and integration smoke tests.
- Monitor errors and data consistency.
- Create a new full backup after successful recovery.
- Close the incident only after evidence and sign-off are recorded.

## 6. Recovery scenarios

| Incident | Preferred response |
|---|---|
| Accidental file/commit change | Restore the affected file/path from reviewed Git history; avoid whole-system rollback |
| Broken deployment | Roll back to last known-good deployed commit and compatible configuration |
| MAIN branch damage | Restore verified commit/ref in a controlled branch/ref operation after review |
| Repository loss | Recreate repository from verified Git bundle; validate refs and access controls |
| Database corruption | Restore matching database-native dump to a separate database, validate, then approved cutover |
| Hostinger account/site loss | Rebuild hosting/site from repository, provider configuration, database, and media backups |
| Credential compromise | Revoke/rotate credentials; do not restore compromised secrets from a backup |
| Storage loss | Retrieve independent versioned copy and validate object inventory/checksums |

## 7. Recovery objectives

The following are target objectives, not measured guarantees:
- Repository data loss target (RPO): up to 12 hours between scheduled full backups; reduce with pre-change snapshots and verified independent replication.
- Database/media RPO: not established until their own backup frequency and consistency method are implemented.
- Recovery time target (RTO): not established until an end-to-end restore drill measures it.

A successful restore drill must record actual elapsed time and data-loss window before publishing RTO/RPO as achieved.

## 8. Restore-drill cadence

- Monthly: isolated Git bundle restore and checksum verification.
- Quarterly: coordinated application + database + media restore rehearsal.
- After major backup-workflow or storage changes: targeted verification before relying on the new design.

Drills must not modify production data or MAIN.

## 9. Incident record template

Record:
- Incident ID and declaration time.
- Affected service/data and suspected cause.
- Selected recovery point, MAIN SHA, workflow run ID, artifact ID.
- SHA-256 verification result and independent-copy location.
- Database/media recovery-point IDs and checksums.
- Isolated restore logs and test results.
- RPO/RTO measured during the exercise.
- Approver, operator, cutover time, and post-restore backup ID.

## 10. Current implementation boundary

The repository currently has a scheduled Git full-backup workflow that creates a Git bundle, source archive, manifest, SHA-256 checksums, validates the archive and bundle through an isolated clone check, and uploads a GitHub Actions artifact with 90-day retention.

The existing infrastructure-domain `BackupService` is a metadata registry, `RebackupService` creates plans only, and the recovery/rerecovery/restorage/redatabase managers are structural scaffolds. They do not yet perform provider copy, database dump, media export, or production restore operations.

The workflow does not by itself prove independent off-site storage, WordPress database recovery, Hostinger uploads/media recovery, LFS/submodule payload recovery, or a successful end-to-end restore. Those are separate implementation and verification work items. Until completed, describe this as repository backup configured—not complete disaster recovery.
